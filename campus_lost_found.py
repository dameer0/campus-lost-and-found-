"""Campus Lost-and-Found Management System | 2026CSAE100
Menu-driven Python project using functions, dictionaries, lists, CSV and rule-based matching.
"""
import csv, os
from datetime import datetime

DATA_FILE = "items.csv"
FIELDS = ["item_id","status","item_name","category","description","location","date_reported","contact","record_state"]

def load_items(filename=DATA_FILE):
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            return [r for r in csv.DictReader(f) if r.get("item_id")]
    except (OSError, csv.Error):
        print("Warning: could not read data file; starting with no records.")
        return []

def save_items(items, filename=DATA_FILE):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer=csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(items)
        return True
    except OSError:
        print("Error: data could not be saved. Check folder permissions.")
        return False

def next_item_id(items):
    ids=[]
    for item in items:
        try: ids.append(int(item["item_id"].replace("ITM","")))
        except (ValueError, KeyError): pass
    return f"ITM{max(ids, default=0)+1:03d}"

def normalize(value):
    return " ".join(value.strip().lower().split())

def report_item(items, status, input_fn=input):
    name=input_fn("Item name: ").strip()
    category=input_fn("Category: ").strip()
    description=input_fn("Description / identifying details: ").strip()
    location=input_fn("Location last seen / found: ").strip()
    date=input_fn("Date (YYYY-MM-DD, blank for today): ").strip()
    contact=input_fn("Contact details: ").strip()
    if not all([name,category,description,location,contact]):
        print("Error: name, category, description, location and contact are required.")
        return False
    if date:
        try: datetime.strptime(date,"%Y-%m-%d")
        except ValueError:
            print("Error: date must use YYYY-MM-DD format.")
            return False
    else: date=datetime.now().strftime("%Y-%m-%d")
    item={"item_id":next_item_id(items),"status":status,"item_name":name,"category":category,
          "description":description,"location":location,"date_reported":date,"contact":contact,"record_state":"Open"}
    items.append(item)
    if save_items(items):
        print(f"Record saved successfully. Item ID: {item['item_id']}")
        return True
    items.remove(item)
    return False

def print_records(records):
    for x in records:
        print(f"\n{x['item_id']} | {x['status']} | {x['item_name']} | {x['category']}")
        print(f"  Details: {x['description']}")
        print(f"  Location/date: {x['location']} / {x['date_reported']}")
        print(f"  Contact: {x['contact']} | State: {x['record_state']}")

def search_items(items, input_fn=input):
    keyword=normalize(input_fn("Search keyword (name/category/description/location): "))
    if not keyword:
        print("Error: search keyword cannot be empty.")
        return []
    matches=[x for x in items if x.get("record_state")=="Open" and keyword in
             " ".join([x.get("item_name",""),x.get("category",""),x.get("description",""),x.get("location","")]).lower()]
    if matches: print_records(matches)
    else: print("No open records matched that keyword.")
    return matches

def suggest_matches(items):
    opened=[x for x in items if x.get("record_state")=="Open"]
    suggestions=[]
    for lost in opened:
        if lost.get("status")!="Lost": continue
        lost_words=set(normalize(lost.get("item_name","")+" "+lost.get("description","")).split())
        for found in opened:
            if found.get("status")!="Found": continue
            same_cat=normalize(lost.get("category",""))==normalize(found.get("category",""))
            same_loc=normalize(lost.get("location",""))==normalize(found.get("location",""))
            found_words=set(normalize(found.get("item_name","")+" "+found.get("description","")).split())
            score=(2 if same_cat else 0)+(2 if same_loc else 0)+min(len(lost_words & found_words),3)
            if score>=2: suggestions.append((score,lost,found))
    suggestions.sort(key=lambda x:x[0],reverse=True)
    if not suggestions: print("No possible lost/found matches found yet.")
    else:
        print("\nPOSSIBLE MATCHES (verify ownership before return)")
        for score,lost,found in suggestions:
            print(f"Score {score}: Lost {lost['item_id']} - {lost['item_name']} ({lost['location']})")
            print(f"          Found {found['item_id']} - {found['item_name']} ({found['location']})")
    return suggestions

def view_records(items):
    if items: print_records(items)
    else: print("No records are currently stored.")

def resolve_item(items, input_fn=input):
    item_id=input_fn("Enter item ID to mark resolved: ").strip().upper()
    for item in items:
        if item.get("item_id","").upper()==item_id and item.get("record_state")=="Open":
            item["record_state"]="Resolved"
            if save_items(items):
                print(f"{item_id} marked as Resolved.")
                return True
            item["record_state"]="Open"
            return False
    print("Error: no open record found with that ID.")
    return False

def show_summary(items):
    summary={"total":len(items),"lost":sum(x.get("status")=="Lost" for x in items),
             "found":sum(x.get("status")=="Found" for x in items),
             "open":sum(x.get("record_state")=="Open" for x in items),
             "resolved":sum(x.get("record_state")=="Resolved" for x in items)}
    print("\nRECORD SUMMARY")
    for key,value in summary.items(): print(f"{key.title()} records: {value}" if key!="total" else f"Total records: {value}")
    return summary

def main():
    items=load_items()
    while True:
        print("\n=== CAMPUS LOST-AND-FOUND MANAGEMENT SYSTEM ===")
        print("1. Report lost item  2. Report found item  3. Search open records")
        print("4. Suggest possible matches  5. View all records  6. Mark resolved")
        print("7. View summary  0. Exit")
        choice=input("Choose an option: ").strip()
        if choice=="1": report_item(items,"Lost")
        elif choice=="2": report_item(items,"Found")
        elif choice=="3": search_items(items)
        elif choice=="4": suggest_matches(items)
        elif choice=="5": view_records(items)
        elif choice=="6": resolve_item(items)
        elif choice=="7": show_summary(items)
        elif choice=="0":
            print("Thank you for using the Campus Lost-and-Found Management System.")
            break
        else: print("Invalid choice. Enter a number from 0 to 7.")

if __name__=="__main__": main()
