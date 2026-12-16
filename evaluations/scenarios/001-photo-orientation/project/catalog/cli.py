import argparse

from .contact_sheets import create_contact_sheet
from .exports import export_adjusted, export_original
from .library import create_preview
from .storage import load_catalog


def main():
    parser = argparse.ArgumentParser()
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("contact-sheet", "preview", "export"):
        action = actions.add_parser(name)
        action.add_argument("catalog")
        if name != "contact-sheet":
            action.add_argument("photo_id")
        if name == "export":
            action.add_argument("--original", action="store_true")
        action.add_argument("output")
    args = parser.parse_args()
    photos = load_catalog(args.catalog)
    if args.action == "contact-sheet":
        create_contact_sheet(photos).save(args.output)
        return
    photo = next((p for p in photos if p.id == args.photo_id), None)
    if photo is None:
        parser.error(f"Unknown photo: {args.photo_id}")
    if args.action == "preview":
        create_preview(photo).save(args.output)
    elif args.original:
        export_original(photo, args.output)
    else:
        export_adjusted(photo, args.output)


if __name__ == "__main__":
    main()
