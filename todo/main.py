import argparse
import json


def load_tasks(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_tasks(path, tasks):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default="tasks.json")
    subcommands = parser.add_subparsers(dest="command", required=True)

    add = subcommands.add_parser("add")
    add.add_argument("title")
    listing = subcommands.add_parser("list")
    done = subcommands.add_parser("done")
    done.add_argument("id", type=int)
    for command in (add, listing, done):
        command.add_argument("--file", default=argparse.SUPPRESS)

    args = parser.parse_args(argv)
    tasks = load_tasks(args.file)

    if args.command == "add":
        task = {
            "id": max((item["id"] for item in tasks), default=0) + 1,
            "title": args.title,
            "done": False,
        }
        tasks.append(task)
        save_tasks(args.file, tasks)
        print(json.dumps(task))
    elif args.command == "list":
        print(json.dumps(tasks, indent=2))
    else:
        for task in tasks:
            if task["id"] == args.id:
                task["done"] = True
                save_tasks(args.file, tasks)
                print(json.dumps(task))
                break
        else:
            parser.error(f"Task {args.id} not found")


if __name__ == "__main__":
    main()
