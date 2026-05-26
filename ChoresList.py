# Source of Strikeout Text Function - https://stackoverflow.com/a/25244576
# Posted by pdw, modified by community. See post 'Timeline' for change history
# Retrieved 2026-05-26, License - CC BY-SA 3.0

def strike(text):
    result = ''
    for c in text:
        result = result + c + '\u0336'
    return result

import numpy as np
from sklearn.linear_model import LinearRegression

# Training Data: [Complexity (1-10), Est. Minutes]
X_train = np.array([[2, 10], [8, 120], [5, 45], [1, 5], [9, 180], [3, 20], [4, 60], [7, 90]])
# Target: [Best Start Hour (8 to 18)]
y_train = np.array([9, 15, 10, 8, 16, 11, 10, 14])

model = LinearRegression()
model.fit(X_train, y_train)


def handle_ChoresList(user_text, current_mode, user_tasks):
    global current_mode_val
    userInput = user_text.strip()

    # 1. Mode Switching
    if userInput.lower() == "complete":
        # Create a Display of Activities & AI Suggested Times For Them
        header = "\nYour Activities & Schedule:\n"
        # task[0] = Name, task[1] = Predicted Hour
        tasks_display = "\n".join(
            [f"{i + 1}. {task[0]} (Scheduled for {task[1]}:00)" for i, task in enumerate(user_tasks, 0)])

        Editing = ("\n\nType a task number to strike it off! Type 'done' to finish the list, and return"
                   + " to the main menu. \n")
        return header + tasks_display + Editing, "edit", user_tasks

    # 2. Input New Tasks
    if current_mode == "list":
        if userInput == "":
            return "\nPlease enter an activity, or type 'complete' if you are done.", "list", user_tasks

        try:
            parts = userInput.split(",")
            task_name = parts[0].strip()
            complexity = int(parts[1].strip())
            minutes = int(parts[2].strip())

            prediction = model.predict([[complexity, minutes]])
            best_hour = int(np.clip(prediction[0], 8, 20))

            user_tasks.append([task_name, best_hour])
            count = len(user_tasks) + 1

            return f"Added! (AI Suggestion: {best_hour}:00). {count}. ", "list", user_tasks

        except:
            # Remind users of the format if prompted wrong
            return "Please enter as: Task, Complexity(1-10), Minutes\nExample: Laundry, 3, 30", "list", user_tasks

    # 3. Strike Out Tasks Already Done
    if current_mode == "edit":
        if userInput.lower() == "done" or userInput.lower() == "complete":
            return ("All set! Returning to the main menu." + "\nWhat would you like to do today?" +
                    " (Ask for Motivation, Advice, or Make a To-Do List) \n" , "menu", [])

        try:
            task_list = int(userInput) - 1

            if 0 <= task_list < len(user_tasks):
                original_name = user_tasks[task_list][0]

                # Check if it's already struck out (contains the combining unicode character)
                if '\u0336' in original_name:
                    # Get rid of strike if user types it again by removing the unicode characters
                    user_tasks[task_list][0] = original_name.replace('\u0336', '')
                    msg = "Restored task!"
                else:
                    user_tasks[task_list][0] = strike(original_name)
                    msg = f"Struck off task {userInput}!"

                # Rebuild the display with the newly modified names
                header = f"\n{msg}\nUpdated Schedule:\n"
                tasks_display = "\n".join(
                    [f"{i + 1}. {task[0]} (Scheduled for {task[1]}:00)" for i, task in enumerate(user_tasks, 0)])

                all_done = all('\u0336' in task[0] for task in user_tasks)

                if all_done:
                    woohoo_message = "\n\nI see you've completed all your tasks today! Well done! Keep up the great work! 👍\n"
                    return (header + tasks_display + woohoo_message +
                            "\nType 'done' to finish and return to the main menu.","edit", user_tasks)

                return (header + tasks_display + "\n\nType another number, or type 'done' to finish"
                        + " and return to the main menu.", "edit", user_tasks)
            else:
                return f"Invalid number. Please choose between 1 and {len(user_tasks)}.", "edit", user_tasks

        except ValueError:
            return "Please enter a valid task number to strike it out, or type 'done'.", "edit", user_tasks

    # Initial Greeting
    return ("\nOkay! Please type in your list of activities you want to get done today."
            " When you're finished, type 'complete'!\n\n"
            "Format: Task Name, Complexity(1-10), Minutes\n\n1. "), "list", []