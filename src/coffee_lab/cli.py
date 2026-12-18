import json
import sys

from . import __version__
from .core import analyze, demo_request
from .grafico import grafico_svg

def print_result(res):
    print("%s · %.0f g / %.0f ml · ratio 1:%.1f (target 1:%.0f) · grind %s · %.0f C · %.0f s"
          % (res["method"], res["coffee_g"], res["water_ml"], res["ratio"],
             res["target_ratio"], res["grind"], res["temp_c"], res["time_s"]))
    print("extraction %.1f%% · TDS %.2f%% · beverage %d ml · verdict %s"
          % (res["extraction_pct"], res["tds_pct"], res["beverage_ml"], res["verdict"]))
    for p in res["schedule"]:
        print("  %3d s  %-6s +%d ml (to %d ml)" % (p["at_s"], p["step"], p["add_ml"], p["to_ml"]))
    for a in res["adjustments"]:
        print("adjust: " + a)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1922 " + __version__)
        elif cmd == "demo":
            print("ARA 1922 — Coffee Brewing Lab (demo, 2026-12-18)")
            print_result(analyze(demo_request()))
        elif cmd == "brew":
            if len(args) < 2:
                print("usage: ara1922 brew exemplo/cafe.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(analyze(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(analyze(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1922 [demo|brew <file>|grafico [path]|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
