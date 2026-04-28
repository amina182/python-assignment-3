import os
import csv
import json


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print("Error: students.csv not found.")
            return False

    def create_output_folder(self, folder='output'):
        print("\nChecking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}")
        else:
            print(f"Output folder already exists: {folder}")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")
        try:
            with open(self.filename, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
        except Exception as e:
            print("Error:", e)

        return self.students

    def preview(self, n=5):
        print("\nFirst 5 rows:")
        print("-" * 30)
        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
        print("-" * 30)


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        low_sleep_gpas = []
        high_sleep_gpas = []

        for s in self.students:
            try:
                sleep = float(s['sleep_hours'])
                gpa = float(s['GPA'])

                if sleep < 6:
                    low_sleep_gpas.append(gpa)
                else:
                    high_sleep_gpas.append(gpa)

            except ValueError:
                print(f"Warning: could not convert value for student {s['student_id']} — skipping row.")
                continue

        avg_low = round(sum(low_sleep_gpas) / len(low_sleep_gpas), 2)
        avg_high = round(sum(high_sleep_gpas) / len(high_sleep_gpas), 2)
        diff = round(avg_high - avg_low, 2)

        print("-" * 30)
        print("Sleep vs GPA Analysis")
        print("-" * 30)

        print(f"Students sleeping < 6 hours : {len(low_sleep_gpas)}")
        print(f"Average GPA (< 6 hours) : {avg_low}")

        print(f"Students sleeping >= 6 hours : {len(high_sleep_gpas)}")
        print(f"Average GPA (>= 6 hours) : {avg_high}")

        print(f"Difference in avg GPA : {diff}")
        print("-" * 30)

        
        self.result = {
            "analysis": "Sleep vs GPA",
            "total_students": len(self.students),
            "low_sleep": {
                "students": len(low_sleep_gpas),
                "avg_gpa": avg_low
            },
            "high_sleep": {
                "students": len(high_sleep_gpas),
                "avg_gpa": avg_high
            },
            "gpa_difference": diff
        }

        
        print("-" * 30)
        print("Lambda / Map / Filter")
        print("-" * 30)

        low_sleep = list(filter(lambda s: float(s['sleep_hours']) < 6, self.students))
        print(f"sleep_hours < 6 : {len(low_sleep)}")

        gpa_values = list(map(lambda s: float(s['GPA']), self.students))
        print(f"GPA values (first 5) : {gpa_values[:5]}")

        stressed = list(filter(lambda s: float(s['mental_stress_level']) > 7, self.students))
        print(f"mental_stress_level > 7 : {len(stressed)}")

        print("-" * 30)

        return self.result

    def print_results(self):
        print("=" * 30)
        print("ANALYSIS RESULT")
        print("=" * 30)

        print(f"\nAnalysis : {self.result['analysis']}")
        print(f"Total students : {self.result['total_students']}")

        print("-" * 30)
        print("Sleep < 6 hours:")
        print(f"Students : {self.result['low_sleep']['students']}")
        print(f"Average GPA : {self.result['low_sleep']['avg_gpa']}")

        print("\nSleep >= 6 hours:")
        print(f"Students : {self.result['high_sleep']['students']}")
        print(f"Average GPA : {self.result['high_sleep']['avg_gpa']}")
        print("-" * 30)

        print(f"\nGPA difference : {self.result['gpa_difference']}")
        print("=" * 30)



class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print("Error saving file:", e)


def main():
    fm = FileManager('students.csv')

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()


if __name__ == "__main__":
    main()