#!/usr/bin/env python3
"""Exercise seek, timed Arabic and English SRT cues and resume in Mira's Mac runtime."""
from pathlib import Path
import argparse
import runpy
import tempfile
import ctypes as c
import time

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('app', type=Path, help='Path to a trusted Mira.app bundle')
    args = parser.parse_args()
    folder = tempfile.TemporaryDirectory()
    wd = Path(folder.name)
    # Eight seconds at 24 fps, independent of user media or network access.
    clip = wd / 'sample.y4m'
    with clip.open('wb') as f:
        f.write(b'YUV4MPEG2 W320 H180 F24:1 Ip A1:1 C420jpeg\n')
        for i in range(192):
            f.write(b'FRAME\n' + bytes([30 + i]) * 57600 + bytes([105] * 14400 + [145] * 14400))
    lib = c.CDLL(str(args.app.resolve() / 'Contents/app/resources/native/macos/libmpv.2.dylib'))
    ptr = c.c_void_p
    char = c.c_char_p

    def bind(name, out, *args):
        fn = getattr(lib, 'mpv_' + name)
        fn.argtypes = list(args)
        fn.restype = out
        return fn
    create = bind('create', ptr)
    initialize = bind('initialize', c.c_int, ptr)
    option = bind('set_option_string', c.c_int, ptr, char, char)
    command = bind('command', c.c_int, ptr, c.POINTER(char))
    get = bind('get_property_string', ptr, ptr, char)
    release = bind('free', None, ptr)
    destroy = bind('terminate_destroy', None, ptr)

    def read(key):
        val = get(handle, key.encode())
        if not val:
            return ''
        try:
            return c.string_at(val).decode()
        finally:
            release(val)

    def send(*args):
        rc = command(handle, (char * (len(args) + 1))(*(x.encode() for x in args), None))
        if rc < 0:
            raise RuntimeError((rc, args[0]))

    def waitfor(test):
        end = time.monotonic() + 10
        while time.monotonic() < end:
            if test():
                return
            time.sleep(0.035)
        raise TimeoutError((read('time-pos'), read('sub-text'), read('track-list/count')))
    captions = runpy.run_path(str(Path(__file__).with_name("fixture-addon.py")))["caption"]
    for (lang, labels) in [('ar', ['البداية', 'المنتصف', 'النهاية']), ('en', ['Start', 'Middle', 'End'])]:
        sub = wd / ('sample.' + lang + '.srt')
        sub.write_text(''.join((f'{i + 1}\n00:00:0{t},100 --> 00:00:0{t + 1},900\n{label}\n\n' for (i, (t, label)) in enumerate(zip([0, 3, 6], labels)))))
        handle = create()
        if not handle:
            raise RuntimeError('Player creation failed')
        try:
            for (name, val) in [('config', 'no'), ('load-scripts', 'no'), ('sub-auto', 'no'), ('audio', 'no'), ('vo', 'null'), ('ao', 'null'), ('pause', 'yes'), ('terminal', 'no')]:
                if option(handle, name.encode(), val.encode()) != 0:
                    raise RuntimeError(name)
            if initialize(handle) != 0:
                raise RuntimeError('Player initialization failed')
            send('loadfile', str(clip))
            waitfor(lambda : read('width') == '320' and read('time-pos'))
            send('sub-add', str(sub), 'select')
            for (t, label) in zip([1, 4, 7], labels):
                send('seek', str(t), 'absolute+exact')
                waitfor(lambda : abs(float(read('time-pos') or '-2') - t) < 0.15 and read('sub-text') == label)
                print(lang, read('time-pos'), read('sub-text'), flush=True)
            send('seek', '1', 'absolute+exact')
            waitfor(lambda : read('sub-text') == labels[0])
            send('set', 'pause', 'no')
            waitfor(lambda : float(read('time-pos') or '0') > 1.4)
            print(lang, 'seek and resume OK', flush=True)
            send('set', 'pause', 'yes')
            # Swap to another track at the same position. Old text must disappear.
            other, middle = ('en', 'Middle') if lang == 'ar' else ('ar', 'المنتصف')
            for episode in (1, 2):
                track = wd / f'{other}-{episode}.vtt'
                track.write_text(captions('/' + track.name), encoding='utf-8')
                send('sub-add', str(track), 'select')
                send('seek', '4', 'absolute+exact')
                expected = f"{middle} · {'Episode' if other == 'en' else 'الحلقة'} {episode}"
                waitfor(lambda: read('sub-text') == expected)
                send('seek', '5.5', 'absolute+exact')
                waitfor(lambda: abs(float(read('time-pos') or '-2') - 5.5) < .15 and not read('sub-text'))
                send('seek', '4', 'absolute+exact')
                waitfor(lambda: read('sub-text') == expected)
            print(lang, 'to', other, 'WebVTT switch, episode change and gap OK', flush=True)
        finally:
            destroy(handle)
    folder.cleanup()
if __name__ == '__main__':
    main()
