import matplotlib.pyplot as plt
class Poll:
    def __init__(self,question,options,allow_multiple=False,is_default=False,):
        self.question=question
        self.options=options
        self.allow_multiple=allow_multiple
        self.is_default=is_default
        self.votes = {i: 0 for i in range(len(options))}

    def plot_results(self):
        if sum(self.votes.values()) == 0:
            print("No votes yet. Nothing to display.")
            return

        vote_counts = list(self.votes.values())
        labels = self.options

        plt.bar(labels, vote_counts, color='green')
        plt.xlabel('Options')
        plt.ylabel('Votes')
        plt.title(self.question)
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()
    def display_poll(self):
        print(f"\nPoll: {self.question}")
        for idx, option in enumerate(self.options, start=1):
            print(f"{idx}. {option}")
    
        if self.allow_multiple:
            print("You may select multiple options separated by commas (e.g., 1,3)")
        else:
            print("Select only one option (e.g., 2)")
    def vote(self):
        self.display_poll()
        while True:
            user_input = input("Your choice(s): ").strip()

            if not user_input:
                print("Input cannot be empty. Try again.")
                continue

            parts = user_input.split(",") if self.allow_multiple else [user_input]

            if not all(p.strip().isdigit() for p in parts):
                print("Invalid input. Enter only numbers. Try again.")
                continue

            indices = [int(p.strip()) - 1 for p in parts]

            if not all(0 <= idx < len(self.options) for idx in indices):
                print("One or more choices are out of range. Try again.")
                continue

            if len(indices) != len(set(indices)):
                print("Duplicate choices detected. Try again.")
                continue

            if not self.allow_multiple and len(indices) > 1:
                print("You can select only one option. Try again.")
                continue

            for idx in indices:
                self.votes[idx] += 1
            print("Vote recorded!\n")
            break

def save_results_to_file(poll):
    with open("poll_results.txt", "a") as f:
        f.write(f"Poll: {poll.question}\n")
        for i, option in enumerate(poll.options):
            f.write(f"{option}: {poll.votes[i]} votes\n")
        f.write("-" * 30 + "\n")

def create_poll():
    question = input("Enter your poll question: ")
    
    while True:
        try:
            num_of_options = int(input("Enter number of options: "))
            if num_of_options < 2:
                print("Please enter at least 2 options.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    options = []
    for i in range(num_of_options):
        opt = input(f"Enter option {i + 1}: ")
        options.append(opt)

    while True:
        multi = input("Allow multiple selections? (yes/no): ").strip().lower()
        if multi in ["yes", "no"]:
            allow_multiple = (multi == "yes")
            break
        else:
            print("Please enter yes or no.")

    while True:
        default = input("Make this the default poll? (yes/no): ").strip().lower()
        if default in ["yes", "no"]:
            is_default = (default == "yes")
            break
        else:
            print("Please enter yes or no.")
 
    return Poll(question, options, allow_multiple, is_default)
polls = []
default_poll = None

while True:
    print("\n===== Poll App Menu =====")
    print("1. Create a new poll")
    print("2. Vote on a poll")
    print("3. Exit")
    print("4. View poll results (without voting)")

    
    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        new_poll = create_poll()
        polls.append(new_poll)
        print("Poll created successfully.")

        if new_poll.is_default:
            default_poll = new_poll
            print("This poll is set as the default poll.")

    elif choice == "2":
        if not polls:
            print("No polls available. Create one first.")
            continue

        if default_poll:
            use_default = input("Use the default poll? (yes/no): ").strip().lower()
            if use_default == "yes":
                default_poll.vote()
                default_poll.plot_results()
                save_results_to_file(default_poll)

                continue

        # Show all polls
        print("\nAvailable Polls:")
        for idx, poll in enumerate(polls, start=1):
            print(f"{idx}. {poll.question}")

        try:
            selected = int(input("Select a poll number: "))
            if 1 <= selected <= len(polls):
                selected_poll = polls[selected - 1]
                selected_poll.vote()
                selected_poll.plot_results()
                save_results_to_file(selected_poll)
            else:
                print("Invalid poll number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "3":
        print("Thank you for using the poll app. Goodbye!")
        break
    elif choice == "4":
        if not polls:
            print("No polls available. Create one first.")
            continue

        print("\nAvailable Polls:")
        for idx, poll in enumerate(polls, start=1):
            print(f"{idx}. {poll.question}")

        try:
            selected = int(input("Select a poll number to view results: "))
            if 1 <= selected <= len(polls):
                selected_poll = polls[selected - 1]
                selected_poll.plot_results()
            else:
                print("Invalid poll number.")
        except ValueError:
            print("Enter a valid number.")
    else:
        print("Invalid choice. Enter 1, 2, 3, or 4.")


