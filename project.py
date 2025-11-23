import json

def load_data():
    with open('information.json', 'r', encoding='utf-8') as file:
        return json.load(file)

data = load_data()

def reload_data():
    global data, students, subjects, absences
    data = load_data()
    students = data["students"]
    subjects = data["subjects"]
    absences = data["absences"]

students = data["students"]
subjects = data["subjects"]
absences = data["absences"]

def select_student():
    print("Оберіть здобувача по номеру:")
    for i in range(0, len(students)):
        print(i + 1, students[i], sep=". ")
    
    student_number = int(input()) - 1
    return student_number

def select_subject():
    print("Оберіть дисципліну по номеру:")
    for i in range(0, len(subjects)):
        print(i + 1, subjects[i], sep=". ")
    
    subject_number = int(input()) - 1
    return subject_number

def execute_command(command):
    global data, students, subjects, absences
    match command:
        case "manage_students":
            print("Виберіть дію")
            print("1. Видалити здобувача")
            print("2. Додати здобувача")
            action = input()
            match action:
                case "1":
                    student_number = select_student()
                    if student_number < 0 or student_number >= len(students):
                        print("Здобувача не знайдено")
                        return
                    student_name = students[student_number]
                    del students[student_number]
                    if student_name in absences:
                        del absences[student_name]
                    with open('information.json', 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=4)
                    reload_data()
                    print(f"Здобувача {student_name} видалено")
                case "2":
                    student_name = input("Введіть дані здобувача: ")
                    data["students"].append(student_name)
                    data["absences"][student_name] = {}
                    for subject in subjects:
                        data["absences"][student_name][subject] = 0
                    with open('information.json', 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=4)
                    reload_data()
                    print(f"Здобувача {student_name} додано")
        
        case "manage_subjects":
            print("Виберіть дію")
            print("1. Видалити дисципліну")
            print("2. Додати дисципліну")
            action = input()
            match action:
                case "1":
                    subject_number = select_subject()
                    if subject_number < 0 or subject_number >= len(subjects):
                        print("Дисципліну не знайдено")
                        return
                    subject_name = subjects[subject_number]
                    del subjects[subject_number]
                    for student_name in students:
                        if student_name in absences and subject_name in absences[student_name]:
                            del absences[student_name][subject_name]
                    with open('information.json', 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=4)
                    reload_data()
                    print(f"Дисципліну {subject_name} видалено")
                case "2":
                    subject_name = input("Введіть дисципліну: ")
                    data["subjects"].append(subject_name)
                    for student_name in students:
                        if student_name in absences:
                            data["absences"][student_name][subject_name] = 0
                    with open('information.json', 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=4)
                    reload_data()
                    print(f"Дисципліну {subject_name} додано")
        
        case "add_absence":
            print("Додати пропуск для:")
            print("1. Окремого здобувача")
            print("2. Декількох здобувачів")
            choice = input()
            
            students_list = []
            
            if choice == "1":
                student_number = select_student()
                error = False
                if student_number < 0 or student_number >= len(students):
                    error = True
                
                while error:
                    print("Здобувач не знайдений.  ", len(students), sep="")
                    student_number = select_student()
                    if not student_number < 0 or not student_number >= len(students):
                        error = False
                        break
                
                students_list.append(student_number)
                print("Здобувач обраний: ", students[student_number], sep="")
            
            elif choice == "2":
                print("Оберіть здобувачів по номерам (через кому, наприклад: 1,3,5):")
                for i in range(0, len(students)):
                    print(i + 1, students[i], sep=". ")
                
                numbers = input("Номери: ")
                numbers_list = numbers.split(",")
                
                for number in numbers_list:
                    try:
                        index = int(number.strip()) - 1
                        if 0 <= index < len(students):
                            students_list.append(index)
                            print("Обрано: ", students[index], sep="")
                        else:
                            print(f"Пропущено неправильний номер: {number}")
                    except:
                        print(f"Пропущено неправильне значення: {number}")
                
                if not students_list:
                    print("Не обрано жодного здобувача")
                    return
            else:
                print("Неправильний вибір")
                return
            
            subject_number = select_subject()
            error = False
            if subject_number < 0 or subject_number >= len(subjects):
                error = True
            
            while error:
                print("Неправильний номер дисципіни", len(subjects), sep="")
                subject_number = select_subject()
                if not subject_number < 0 or not subject_number >= len(subjects):
                    break
            
            print("Ви обрали дисципліну: ", subjects[subject_number], sep="")
            
            for student_index in students_list:
                if students[student_index] in data["absences"] and subjects[subject_number] in data["absences"][students[student_index]]:
                    data["absences"][students[student_index]][subjects[subject_number]] += 1
                    print(f"Пропуск додано для {students[student_index]}: {data['absences'][students[student_index]][subjects[subject_number]]}")
                else:
                    print(f"Помилка для {students[student_index]}: Здобувача або дисципліну не знайдено.")
            
            with open('information.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            reload_data()
            print("Всі пропуски успішно додано")
        
        case "check":
            print("Який перегляд обрати?")
            print("1. Перегляд усієї групи")
            print("2. Перегляд окремого здобувача")
            choice = input()
            match choice:
                case "1":
                    print("Інформація про группу")
                    for i in range(0, len(students)):
                        print("    ", students[i], ": ", sep="")
                        for j in range(0, len(subjects)):
                            if students[i] in data["absences"] and subjects[j] in data["absences"][students[i]]:
                                print("        ", subjects[j], ": ", data["absences"][students[i]][subjects[j]], sep="")
                            else:
                                print("        ", subjects[j], ": 0 (дані відсутні)", sep="")
                case "2":
                    student_number = select_student()
                    if student_number < 0 or student_number >= len(students):
                        print("Неправильний номер здобувача")
                        return
                    student_name = students[student_number]
                    print("Інформація про здобувача: ", student_name, sep="")
                    for i in range(0, len(subjects)):
                        if student_name in data["absences"] and subjects[i] in data["absences"][student_name]:
                            print("    ", subjects[i], ": ", data["absences"][student_name][subjects[i]], sep="")
                        else:
                            print("    ", subjects[i], ": 0 (дані відсутні)", sep="")

while True:
    print("\nВведіть команду:")
    print("manage_students - Керування здобувачами (додати/видалити)")
    print("manage_subjects - Керування дисциплінами (додати/видалити)")
    print("add_absence - Внести пропуск")
    print("check - Переглянути журнал відвідування")
    print("exit - Вихід")
    command = input("Команда: ")
    
    if command == "exit":
        print("До побачення!")
        break
    
    execute_command(command)