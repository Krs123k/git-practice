#!/usr/bin/env python3
"""
Quick demo of the Student Management Database System
This script demonstrates basic database operations without the full CLI interface
"""

from database_manager import DatabaseManager

def demo_database_operations():
    """Demonstrate basic database operations"""
    print("🎓 Student Management Database Demo")
    print("=" * 50)
    
    # Initialize database
    db = DatabaseManager("demo.db")
    
    print("\n1️⃣ Adding Students...")
    students_data = [
        ("Alice Johnson", "alice@university.edu", 20, "Computer Science"),
        ("Bob Wilson", "bob@university.edu", 22, "Mathematics"),
        ("Carol Smith", "carol@university.edu", 21, "Physics")
    ]
    
    student_ids = []
    for name, email, age, course in students_data:
        student_id = db.add_student(name, email, age, course)
        if student_id:
            student_ids.append(student_id)
            print(f"   ✅ Added: {name}")
    
    print(f"\n2️⃣ Adding Grades...")
    grades_data = [
        (student_ids[0], "Programming", 95),
        (student_ids[0], "Mathematics", 88),
        (student_ids[1], "Calculus", 92),
        (student_ids[1], "Statistics", 87),
        (student_ids[2], "Quantum Physics", 91),
        (student_ids[2], "Classical Mechanics", 89)
    ]
    
    for student_id, subject, grade in grades_data:
        if db.add_grade(student_id, subject, grade):
            student = db.get_student_by_id(student_id)
            print(f"   ✅ {student[1]}: {subject} = {grade}")
    
    print(f"\n3️⃣ Displaying All Students...")
    students = db.get_all_students()
    print(f"   Found {len(students)} students:")
    for student in students:
        print(f"   📋 ID: {student[0]}, Name: {student[1]}, Course: {student[4]}")
    
    print(f"\n4️⃣ Student Details with Grades...")
    for student_id in student_ids[:2]:  # Show details for first 2 students
        student = db.get_student_by_id(student_id)
        grades = db.get_student_grades(student_id)
        
        print(f"\n   👤 {student[1]} ({student[2]})")
        print(f"      Course: {student[4]}, Age: {student[3]}")
        
        if grades:
            total = sum(grade[1] for grade in grades)
            average = total / len(grades)
            print(f"      📊 Grades: {len(grades)} subjects, Average: {average:.1f}")
            for grade in grades:
                print(f"         • {grade[0]}: {grade[1]}")
    
    print(f"\n5️⃣ Search Functionality...")
    search_results = db.search_students("Alice")
    print(f"   🔍 Search for 'Alice': {len(search_results)} result(s)")
    for result in search_results:
        print(f"      Found: {result[1]} ({result[2]})")
    
    print(f"\n6️⃣ Database Statistics...")
    stats = db.get_student_statistics()
    print(f"   📈 Total Students: {stats['total_students']}")
    print(f"   📈 Total Grades: {stats['total_grades']}")
    print(f"   📈 Average Grade: {stats['average_grade']:.2f}")
    
    print(f"\n7️⃣ Update Student...")
    if student_ids:
        success = db.update_student(student_ids[0], age=21, course="Advanced Computer Science")
        if success:
            updated_student = db.get_student_by_id(student_ids[0])
            print(f"   ✅ Updated: {updated_student[1]} - Age: {updated_student[3]}, Course: {updated_student[4]}")
    
    print(f"\n🏁 Demo completed successfully!")
    print(f"   📁 Database saved as: demo.db")
    print(f"   🚀 Run 'python main.py' for the full interactive interface")
    
    # Close database connection
    db.close_connection()

if __name__ == "__main__":
    try:
        demo_database_operations()
    except Exception as e:
        print(f"❌ Error during demo: {e}")
