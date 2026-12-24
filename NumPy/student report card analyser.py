import pandas as pd
print("="*60)
print("       STUDENT REPORT CARD ANALYSER")
print("="*60)
data={
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"
            "martha","Mathew","John","Smith","Jane"
            "Simantha","Lucy","Tom","Jerry","Anna"
            "Liam","Emma","Noah","Olivia","Ava"],
    "Math": [100, 85, 92, 78, 95, 88, 76, 90, 82, 89, 91, 87, 94, 80, 86, 93, 84, 79, 81, 83],
    "Science": [95, 88, 90, 82, 91, 85, 80, 89, 87, 92, 84, 86, 93, 81, 83, 94, 79, 78, 77, 76],
    "English": [88, 92, 85, 90, 87, 91, 89, 84, 86, 93, 82, 81, 94, 83, 80, 95, 79, 78, 77, 76],
    "History": [90, 85, 88, 92, 87, 91, 89, 84, 86, 93, 82, 81, 94, 83, 80, 95, 79, 78, 77, 76],
    "CS": [95, 88, 90, 82, 91, 85, 80, 89, 87, 92, 84, 86, 93, 81, 83, 94, 79, 78, 77, 76]}
df=pd.DataFrame(data)
print("\n STEP 1: Computing Totals and Averages...")
df["Total"]= df[["Math","Science","English","History","CS"]].sum(axis=1)
df["Average"]=df["Total"]/5
def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >=70:
        return "B"
    elif avg >=60:
        return "C"
    elif avg >=50:
        return "D"
    else:
        return "F"
df["Grade"]=df["Average"].apply(assign_grade)
subjects=["Math","Science","English","History","CS"]
df["passed_all"]=df[subjects].min(axis=1)>=50
df["Status"]=df["passed_all"].map({True: "PASS", False: "FAIL"})

print("\n FULL CLASS REPORT")
print("-"*60)
display_cols=["Name","Math","Science","English","History","CS","Total","Average","Grade","Status"]
pd.set_option("display.width",120)
pd.set_option("display.max_columns",10)
print(df[display_cols].to_string(index=False))
passed_df=df[df["passed_all"]==True].copy()

print(f"\n STUDENTS WHO PASSED ALL SUBJECTS:{len(passed_df)}/{len(df)}")
top5=passed_df.sort_values("Average",ascending=False).head(5)

print("\n TOP 5 STUDENTS(by Average)")
print("-"*45)
print(top5[["Name","Average","Grade"]].to_string(index=False))

print("\n SUBJECT-WISE CLASS PERFORMANCE")
print("-"*45)
for subj in subjects:
    col=df[subj]
    pass_count=(col>=40).sum()
    print(f"{subj:<10}: avg={col.mean():.1f} high={col.max()} low={col.min()} pass={pass_count}/20")

print("\n GRADE DEMINTRATION")
print("-"*25)
grade_counts=df["Grade"].value_counts().sort_index()
for grade, count in grade_counts.items():
        bar=" "*count
        print(f"{grade:<3} {bar} ({count})")

failed_df=df[df["failed_df"]==False]
print(f"\n FAILED STUDENTS({len(failed_df)})")
print("-"*45)
for _, row in failed_df.iterrows():
            failed_subject=[s for s in subjects if row[s]<40]
            print(f"{row['name']:<12}:Failed in{failed_subject}")

print("\n"+"="*60)
