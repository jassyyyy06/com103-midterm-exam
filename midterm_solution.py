project_title = input("Project title: ")
group_name = input("Group name: ")
print("\n============================================")
print("COM 103 PROJECT -- TASK TYPES")
print("============================================")
task_names = [
    "Program Logic / Coding",
    "UI / Output Formatting",
    "Testing & Debugging",
    "Documentation / README",
    "Presentation Slides",
]
task_hours = [6,3,2,2,2]
for i in range(len(task_names)):
    print(f"{i+1}. {task_names[i]:<30}[{task_hours[i]}h]")
    print("============================================\n")
assigned_task = []
assigned_members = []
assigned_status = []
assigned_points = []
assigned_hours = []

total_points = 0
task_count = 0

for i in range(4):
    print(f"--- TASK {i+1}---")
    task_number = int(input("Task number (0 to skip): "))

    if task_number == 0:
        continue
    if 1 <= task_number <=5:
        member = input("Member name: ")
        status = input("Status (done/pending): ")

        if status == "done":
            points = 2
        else:
            points = 1
    
    assigned_task.append(task_names[task_number - 1])
    assigned_hours.append(task_hours[task_number - 1])
    assigned_members.append(member)
    assigned_status.append(status)
    assigned_points.append(points)
    total_points += points
    task_count += 1

if task_count > 0:
    max_points = task_count * 2
    progress = int((total_points / max_points) * 100)
else:
    max_points = 0
    progress = 0

if progress >= 75:
    project_status = "PROJECT READY!"
elif progress >= 50:
    project_status = "ON TRACK."
else:
    project_status = "NEEDS MORE WORK!"

    print("============================================")
    print(f" {project_title} -- TASK BOARD")
    print("============================================")
    print(f"Project : {project_title}")
    print(f"Group : {group_name}")
    print("--------------------------------------------")

for i in range(len(assigned_task)):
    print(f"[{i+1}] {assigned_task[i]:<25} [{assigned_hours[i]}h]")

    print(f" Assigned to : {assigned_members[i]}")
    print(f" Status : {assigned_status[i]}")
    print(f" Points : {assigned_points[i]} / 2\n")
    print("--------------------------------------------")
    print(f"Points Earned : {total_points} / {max_points}")
    print(f"Progress : {progress}%")
    print(f"Project Status : {project_status}")
    print("============================================")


