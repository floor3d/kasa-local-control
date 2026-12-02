import argparse
import asyncio

from kasa import Discover

DEFAULT_PREFIX = "Kasa_Smart Plug_2146_"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Toggle or set the state of a child outlet on a Kasa power strip."
    )
    parser.add_argument(
        "--host", required=True, help="IP address or hostname of the device"
    )
    parser.add_argument(
        "--child",
        required=True,
        help="Child index (e.g. 0-5), appended to --prefix; "
        "a full alias or device ID also works",
    )
    parser.add_argument(
        "--prefix",
        default=DEFAULT_PREFIX,
        help=f"Prefix prepended to the child index (default: {DEFAULT_PREFIX!r})",
    )

    state = parser.add_mutually_exclusive_group()
    state.add_argument("--on", action="store_true", help="Turn the child on")
    state.add_argument("--off", action="store_true", help="Turn the child off")
    return parser.parse_args()


async def main():
    args = parse_args()
    targets = {args.child, f"{args.prefix}{args.child}"}

    dev = await Discover.discover_single(args.host)
    await dev.update()
    try:
        child = next(
            (c for c in dev.children if c.alias in targets or c.device_id in targets),
            None,
        )
        if child is None:
            raise SystemExit(
                f"No child matching {sorted(targets)!r}; "
                f"found: {[c.alias for c in dev.children]}"
            )

        if args.on:
            turn_on = True
        elif args.off:
            turn_on = False
        else:  # toggle (default)
            turn_on = child.is_off

        print(f"Changing state of child {args.child} to {'on' if turn_on else 'off'}")
        await (child.turn_on() if turn_on else child.turn_off())
    finally:
        await dev.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
