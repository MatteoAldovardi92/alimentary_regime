import yaml
import os

def load_yaml(file_path):
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)

def generate_grocery_list():
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    recipes_path = os.path.join(base_path, 'data', 'recipes.yaml')
    plan_path = os.path.join(base_path, 'weekly_plan.yaml')
    output_path = os.path.join(base_path, 'grocery_list_generated.md')

    recipes = load_yaml(recipes_path)
    plan = load_yaml(plan_path)

    totals = {}

    for day, details in plan.items():
        day_type = details['day_type'].lower() + '_days'
        variation = 'variation_' + str(details['variation'])
        
        if day_type in recipes and variation in recipes[day_type]:
            meals = recipes[day_type][variation]['meals']
            for meal_name, ingredients in meals.items():
                for ing in ingredients:
                    key = (ing['item'], ing['unit'])
                    totals[key] = totals.get(key, 0) + ing['amount']
        else:
            print(f"Warning: Variation {variation} for {day_type} not found.")

    with open(output_path, 'w') as f:
        f.write("# Generated Grocery List\n\n")
        f.write("This list is automatically generated based on your weekly plan.\n\n")
        
        # Grouping by category would be nice, but for now just alphabetical
        sorted_items = sorted(totals.items(), key=lambda x: x[0][0])
        
        f.write("## 🛒 All Ingredients\n")
        for (item, unit), amount in sorted_items:
            # Format amount to be pretty (no .0 if integer)
            formatted_amount = f"{amount:g}" if isinstance(amount, (int, float)) else amount
            f.write(f"* [ ] {item}: {formatted_amount} {unit}\n")

    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    generate_grocery_list()
