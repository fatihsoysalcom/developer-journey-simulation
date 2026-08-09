class Developer:
    def __init__(self, name):
        self.name = name
        self.skills = set()
        self.projects_completed = []

    def learn_skill(self, skill_name):
        # Concept: Öğrenmek (Learning) - Developer acquires new knowledge.
        if skill_name not in self.skills:
            self.skills.add(skill_name)
            print(f"[{self.name}] Learned: '{skill_name}'")
        else:
            print(f"[{self.name}] Already knows: '{skill_name}'")

    def produce_project(self, project_name, required_skills):
        # Concept: Üretmek (Producing) - Developer applies skills to create something.
        if all(skill in self.skills for skill in required_skills):
            self.projects_completed.append(project_name)
            print(f"[{self.name}] Produced: '{project_name}' (Skills used: {', '.join(required_skills)})")
            return True
        else:
            missing_skills = [s for s in required_skills if s not in self.skills]
            print(f"[{self.name}] Cannot produce '{project_name}'. Missing skills: {', '.join(missing_skills)}")
            return False

    def teach_skill(self, skill_name):
        # Concept: Öğretmek (Teaching) - Developer shares acquired knowledge.
        if skill_name in self.skills:
            print(f"[{self.name}] Teaching: '{skill_name}' - Sharing knowledge benefits the community!")
        else:
            print(f"[{self.name}] Cannot teach '{skill_name}'. Not yet learned.")

# Simulate a developer's journey based on the article's core principles
if __name__ == "__main__":
    dev = Developer("Ayşe") # A developer named Ayşe

    print("--- Developer Journey: Learning, Producing, Teaching ---")
    print(f"Starting journey for {dev.name}...\n")

    # Phase 1: Continuous Learning (Öğrenmek)
    print("--- Phase 1: Learning New Skills ---")
    dev.learn_skill("Python Basics")
    dev.learn_skill("Git Version Control")
    dev.learn_skill("Web Frameworks (Flask)")
    dev.learn_skill("Python Basics") # Trying to learn an already known skill
    print()

    # Phase 2: Producing Projects (Üretmek)
    print("--- Phase 2: Producing Projects ---")
    # Attempt to build a project with current skills
    dev.produce_project("Simple REST API", ["Python Basics", "Web Frameworks (Flask)", "Git Version Control"])

    # Attempt to build a more complex project, might require more learning
    dev.produce_project("Data Analysis Dashboard", ["Python Basics", "Data Visualization", "Database Management"])
    print()

    # Learning more to enable more production
    print("--- Phase 1.5: Learning More ---")
    dev.learn_skill("Data Visualization")
    dev.learn_skill("Database Management")
    print()

    # Re-attempting the complex project after learning
    print("--- Phase 2.5: Producing More ---")
    dev.produce_project("Data Analysis Dashboard", ["Python Basics", "Data Visualization", "Database Management"])
    print()

    # Phase 3: Teaching and Sharing (Öğretmek)
    print("--- Phase 3: Teaching and Sharing Knowledge ---")
    dev.teach_skill("Python Basics")
    dev.teach_skill("Git Version Control")
    dev.teach_skill("Machine Learning") # Cannot teach yet
    print()

    print("--- Journey Summary ---")
    print(f"{dev.name}'s current skills: {', '.join(sorted(list(dev.skills)))}")
    print(f"{dev.name} completed projects: {', '.join(dev.projects_completed)}")
    print("\n--- Developer Journey Continues! ---")
