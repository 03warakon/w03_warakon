#  insert list
todo_list = []

todo_list.append("home work")
todo_list.append("work out")
todo_list.append("Gaming")

more_tasks = ["cleaning","washing"]

todo_list.extend(more_tasks)
todo_list.insert(1,"morning")
todo_list.insert(3,"sleeping")

print(todo_list)
