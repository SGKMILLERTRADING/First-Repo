"""Build the werewolf then render inspection views, in one process.

    python3 build_and_render.py [outdir]
"""
import bpy
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    out = "/tmp/wolfrender"
    for a in sys.argv:
        if a.startswith("--out="):
            out = a.split("=", 1)[1]

    bpy.ops.wm.read_factory_settings(use_empty=True)

    builder = load("werewolf_cine", os.path.join(HERE, "WerewolfCine.py"))
    col, objs, report = builder.build_all()
    print("\nBUILD COMPLETE")
    for k, v in report.items():
        print("   %-18s %s" % (k, v))

    renderer = load("render_preview", os.path.join(HERE, "render_preview.py"))
    sys.argv = [sys.argv[0], out]
    renderer.OUT = out
    renderer.main()


if __name__ == "__main__":
    main()
