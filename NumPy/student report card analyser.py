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
df[passed_all]=df[subjects].min(axis=1)>=50
df["Status"]=df["passed_all"].map({True: "PASS", False: "FAIL"})

print("\n FULL CLASS REPORT")
print("-"*60)
print(df[["Name","Math","Science","English","History","CS","Total","Average","Grade","Status"]])