
import streamlit as spin
import pandas as tusk

spin.title("Student Performance Dashboard")

# Initialize student records
if "students" not in spin.session_state:
    spin.session_state.students = []

# Add student form
with spin.form("student_form"):
    name = spin.text_input("Student name").strip()
    subject = spin.text_input("Subject").strip()

    marks = spin.number_input(
        "Marks out of 100",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = spin.form_submit_button("Add Student")

    if submitted:
        if name and subject:
            spin.session_state.students.append({
                "Name": name,
                "Subject": subject,
                "Marks": marks
            })
            spin.success("Student added!")
        else:
            spin.warning("Please enter student name and subject.")

students = spin.session_state.students

if students:

    df = tusk.DataFrame(students)

    # Class statistics
    spin.subheader("Class Statistics")

    col1, col2, col3 = spin.columns(3)

    col1.metric("Students", len(df))
    col2.metric("Average", f"{df['Marks'].mean():.1f}")
    col3.metric("Highest", int(df["Marks"].max()))

    # Student records
    spin.subheader("Student Records")
    spin.dataframe(df, use_container_width=True)

    # Filter students
    spin.subheader("Filter Students")

    col1, col2 = spin.columns(2)

    with col1:
        if spin.button("Show Passing Students"):
            passing = df[df["Marks"] >= 50]
            spin.dataframe(passing, use_container_width=True)

    with col2:
        if spin.button("Show Failing Students"):
            failing = df[df["Marks"] < 50]
            spin.dataframe(failing, use_container_width=True)

    # Subject analysis
    spin.subheader("Number of Students in Each Subject")

    student_count = df.groupby("Subject")["Name"].count()
    spin.write(student_count)

    spin.subheader("Subject Performance Analysis")

    subject_stats = df.groupby("Subject").agg(
        Highest_Marks=("Marks", "max"),
        Lowest_Marks=("Marks", "min"),
        Student_Count=("Name", "count"),
        Average=("Marks", "mean")
    ).reset_index()
    subject_stats.index = range(1, len(subject_stats) + 1)

    spin.dataframe(subject_stats, use_container_width=True)

    # Subject with highest average
    average_marks = df.groupby("Subject")["Marks"].mean()

    highest_average = average_marks.idxmax()

    spin.subheader("Subject with Highest Average Marks")
    spin.write(highest_average)
    spin.write(f"Average Marks: {average_marks.max():.2f}")

    # Top 3 students
    spin.subheader("Top 3 Students")

    top_students = df.nlargest(3, "Marks")[["Name", "Subject", "Marks"]]
    spin.table(top_students)

    # Lowest 2 students
    spin.subheader("Lowest 2 Students")

    lowest_students = df.nsmallest(2, "Marks")[["Name", "Subject", "Marks"]]
    spin.table(lowest_students)

    # Student ranking
    spin.subheader("Student Ranking")

    df["Rank"] = df["Marks"].rank(
        method="dense",
        ascending=False
    )

    spin.dataframe(
        df.sort_values("Rank"),
        use_container_width=True
    )

    # Highest and lowest marks by subject
    spin.subheader("Highest Marks in Each Subject")

    highest_marks = df.groupby("Subject")["Marks"].max()
    spin.write(highest_marks)

    spin.subheader("Lowest Marks in Each Subject")

    lowest_marks = df.groupby("Subject")["Marks"].min()
    spin.write(lowest_marks)

    # Sorting
    spin.subheader("Sort Student Records")

    sort_option = spin.selectbox(
        "Choose sorting order:",
        ["Highest to Lowest", "Lowest to Highest"]
    )

    if sort_option == "Highest to Lowest":
        sorted_df = df.sort_values(
            by="Marks",
            ascending=False
        )
    else:
        sorted_df = df.sort_values(
            by="Marks",
            ascending=True
        )

    spin.dataframe(sorted_df, use_container_width=True)

    # Passing students sorted
    spin.subheader("Passing Students - Sorted")

    passing_students = df[df["Marks"] >= 50]

    sorted_passing = passing_students.sort_values(
        by="Marks",
        ascending=False
    )

    spin.dataframe(sorted_passing, use_container_width=True)

    # Marks comparison
    spin.subheader("Marks Comparison")

    spin.bar_chart(df.set_index("Name")["Marks"])

    # Clear records
    if spin.button("Clear All Records"):
        spin.session_state.students = []
        spin.rerun()

else:
    spin.info("Add a student to get started.")
