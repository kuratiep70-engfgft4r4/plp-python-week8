import random


# Tool 1: Manages a dynamic to-do list where tasks can be viewed, added, or removed.
def todo_list_tool(tasks):
  while True:
    print("\n--- To-Do List Manager ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Back to main menu")

    action = input("Select an action (1-4): ").strip()

    if action == "1":
      if len(tasks) == 0:
        print("Your to-do list is currently empty.")
      else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
          print(f"  {index}. {task}")

    elif action == "2":
      new_task = input("Enter a new task: ").strip()
      if new_task:
        tasks.append(new_task)
        print(f"Added '{new_task}' to your to-do list!")
      else:
        print("Task cannot be empty.")

    elif action == "3":
      if len(tasks) == 0:
        print("There are no tasks to remove.")
      else:
        for index, task in enumerate(tasks, start=1):
          print(f"  {index}. {task}")
        try:
          num = int(input("Enter the task number to remove: "))
          if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Removed '{removed}' from your list.")
          else:
            print(f"Please choose a number between 1 and {len(tasks)}.")
        except ValueError:
          print("Please enter a valid number.")

    elif action == "4":
      print("Returning to the main menu...")
      break

    else:
      print(f"'{action}' is not a valid option. Please enter 1, 2, 3, or 4.")


# Tool 2: Runs an interactive number-guessing game between 1 and 20 with hints.
def guessing_game_tool():
  secret = random.randint(1, 20)
  attempts = 0
  print("\n--- Number-Guessing Game ---")
  print("I am thinking of a number between 1 and 20.")

  while True:
    guess_text = input("Take a guess: ").strip()
    try:
      guess = int(guess_text)
    except ValueError:
      print(f"'{guess_text}' is not a whole number. Try again!")
      continue

    attempts += 1

    if guess < 1 or guess > 20:
      print("Stay within 1 to 20!")
    elif guess < secret:
      print(f"{guess} is too low! Try a higher number.")
    elif guess > secret:
      print(f"{guess} is too high! Try a lower number.")
    else:
      print(f"Spot on! You guessed {secret} in {attempts} attempt(s)!")
      break


# Tool 3: Performs basic arithmetic (+, -, *, /) on two numbers safely.
def calculator_tool():
  print("\n--- Quick Calculator ---")
  try:
    num1 = float(input("Enter the first number: "))
    operator = input("Choose an operator (+, -, *, /): ").strip()
    num2 = float(input("Enter the second number: "))
  except ValueError:
    print("Invalid number entered. Returning to menu.")
    return

  if operator == "+":
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")
  elif operator == "-":
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")
  elif operator == "*":
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")
  elif operator == "/":
    if num2 == 0:
      print("Cannot divide by zero!")
    else:
      result = num1 / num2
      print(f"Result: {num1} / {num2} = {round(result, 4)}")
  else:
    print(f"'{operator}' is not supported. Please use +, -, *, or /.")


# Main program loop: displays the toolkit menu and routes user choices.
def main():
  tasks = []
  print("====================================")
  print(" Welcome to Your Personal Mini-Toolkit!")
  print("====================================")

  while True:
    print("\n====================================")
    print("   PERSONAL MINI-TOOLKIT MENU")
    print("====================================")
    print("1. To-Do List Manager")
    print("2. Number-Guessing Game")
    print("3. Quick Calculator")
    print("4. Quit")
    print("------------------------------------")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
      todo_list_tool(tasks)
    elif choice == "2":
      guessing_game_tool()
    elif choice == "3":
      calculator_tool()
    elif choice == "4":
      print("\nThanks for using the Personal Mini-Toolkit. Goodbye!")
      break
    else:
      print(
          f"\nSorry, '{choice}' is not on the menu. Please enter 1, 2, 3, or 4."
      )


if __name__ == "__main__":
  main()
