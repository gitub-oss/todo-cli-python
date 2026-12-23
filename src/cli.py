import argparse
from src.todo import add_task, list_tasks, complete_task, delete_task


def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de tâches CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Ajouter une tâche")
    add_parser.add_argument("title", help="Titre de la tâche")

    subparsers.add_parser("list", help="Lister toutes les tâches")

    done_parser = subparsers.add_parser("done", help="Marquer une tâche comme terminée")
    done_parser.add_argument("id", type=int, help="ID de la tâche")

    del_parser = subparsers.add_parser("delete", help="Supprimer une tâche")
    del_parser.add_argument("id", type=int, help="ID de la tâche")

    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.title)
        print(f"Tâche ajoutée : [{task['id']}] {task['title']}")
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("Aucune tâche pour le moment.")
            return
        for t in tasks:
            status = "✓" if t["done"] else " "
            print(f"[{status}] {t['id']} - {t['title']}")
    elif args.command == "done":
        task = complete_task(args.id)
        if task:
            print(f"Tâche terminée : [{task['id']}] {task['title']}")
        else:
            print(f"Aucune tâche trouvée avec l'ID {args.id}.")
    elif args.command == "delete":
        if delete_task(args.id):
            print(f"Tâche {args.id} supprimée.")
        else:
            print(f"Aucune tâche trouvée avec l'ID {args.id}.")


if __name__ == "__main__":
    main()
