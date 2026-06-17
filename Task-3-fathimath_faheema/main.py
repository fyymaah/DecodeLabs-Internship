from recommender import TechStackRecommender


def main():
    print("=" * 50)
    print("TECH STACK RECOMMENDER")
    print("=" * 50)
    print("\nEnter your skills to get job recommendations")
    print("Example: Python SQL Machine Learning")
    print()
    
    recommender = TechStackRecommender()
    
    while True:
        user_input = input("\nEnter skills (or 'quit' to exit): ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input:
            print("Please enter at least 3 skills")
            continue
        
        skills = [s.strip() for s in user_input.split(',')]
        if len(skills) < 3:
            print("Please enter at least 3 skills separated by commas")
            continue
        
        print("\nFinding recommendations...")
        recommendations = recommender.get_recommendations(skills)
        
        print("\n" + "=" * 50)
        print("RECOMMENDED JOB ROLES")
        print("=" * 50)
        
        for i, rec in enumerate(recommendations, 1):
            print(f"\n{i}. {rec['role']}")
            print(f"   Match: {rec['score']:.2%}")
            print(f"   Skills: {rec['skills']}")
            print(f"   Description: {rec['description']}")
            print("-" * 40)


if __name__ == "__main__":
    main()