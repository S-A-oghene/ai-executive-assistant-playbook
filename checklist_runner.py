#!/usr/bin/env python3
"""
AI Executive Assistant Playbook - Interactive Checklist Runner
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHECKLIST_DIR = os.path.join(BASE_DIR, 'checklists')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    print("\n" + "="*50)
    print(f"   {title}")
    print("="*50 + "\n")

def run_start_of_day():
    clear_screen()
    print_header("START-OF-DAY CHECKLIST")
    checklist = [
        "Review calendar for today's meetings",
        "Review top 3 priorities",
        "Review outstanding commitments",
        "Review deadlines for next 7 days",
        "Review unresolved decisions",
        "Review project risks and blockers",
        "Identify meetings needing preparation",
        "Identify potential schedule conflicts",
        "Anticipate what leadership may need"
    ]
    completed = 0
    pending = []
    print("📋 Go through each item and mark as done:\n")
    for i, item in enumerate(checklist, 1):
        while True:
            ans = input(f"{i:2}. {item} – (y/n): ").strip().lower()
            if ans in ['y', 'yes']:
                print("   ✅ Completed")
                completed += 1
                break
            elif ans in ['n', 'no']:
                print("   ⏳ Pending")
                pending.append(item)
                break
            else:
                print("   Please enter 'y' or 'n'")
    print("\n" + "-"*50)
    print(f"\n📊 Summary: {completed}/{len(checklist)} items completed")
    if pending:
        print("\n⏳ Pending items:")
        for p in pending:
            print(f"   - {p}")
    print("\n" + "="*50)
    print("✨ Checklist complete. Have a productive day!")
    print("="*50 + "\n")

def run_end_of_day():
    clear_screen()
    print_header("END-OF-DAY CHECKLIST")
    checklist = [
        "Confirm completed actions",
        "Update outstanding actions",
        "Verify important outcomes",
        "Record decisions made today",
        "Identify unresolved risks",
        "Note new blockers or issues",
        "Prepare next day's priorities",
        "Prepare concise leadership update"
    ]
    completed = 0
    pending = []
    print("📋 Go through each item and mark as done:\n")
    for i, item in enumerate(checklist, 1):
        while True:
            ans = input(f"{i:2}. {item} – (y/n): ").strip().lower()
            if ans in ['y', 'yes']:
                print("   ✅ Completed")
                completed += 1
                break
            elif ans in ['n', 'no']:
                print("   ⏳ Pending")
                pending.append(item)
                break
            else:
                print("   Please enter 'y' or 'n'")
    print("\n" + "-"*50)
    print(f"\n📊 Summary: {completed}/{len(checklist)} items completed")
    if pending:
        print("\n⏳ Pending items:")
        for p in pending:
            print(f"   - {p}")
    print("\n" + "="*50)
    print("✨ End-of-day checklist complete. Good work!")
    print("="*50 + "\n")

def view_markdown(filename):
    path = os.path.join(CHECKLIST_DIR, filename)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            print(f.read())
    else:
        print(f"❌ File not found: {path}")

def main():
    while True:
        clear_screen()
        print_header("AI EXECUTIVE ASSISTANT PLAYBOOK")
        print("📋 Select a checklist:")
        print("  1. Start of Day Checklist (interactive)")
        print("  2. End of Day Checklist (interactive)")
        print("  3. View Start of Day Checklist (Markdown)")
        print("  4. View End of Day Checklist (Markdown)")
        print("  5. View Escalation Example")
        print("  0. Exit")
        print("-"*30)
        choice = input("Choose an option: ").strip()
        if choice == '1':
            run_start_of_day()
            input("\nPress Enter to continue...")
        elif choice == '2':
            run_end_of_day()
            input("\nPress Enter to continue...")
        elif choice == '3':
            view_markdown('start_of_day.md')
            input("\nPress Enter to continue...")
        elif choice == '4':
            view_markdown('end_of_day.md')
            input("\nPress Enter to continue...")
        elif choice == '5':
            path = os.path.join(BASE_DIR, 'examples', 'escalation.md')
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    print(f.read())
            else:
                print("❌ Escalation example not found.")
            input("\nPress Enter to continue...")
        elif choice == '0':
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid option.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()