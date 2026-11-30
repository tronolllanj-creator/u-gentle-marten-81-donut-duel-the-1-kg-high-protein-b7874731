import os

# Define the donut recipe as a constant with the exact required text
RECIPE = """Enjoy a tender crumb and golden crisp outside with these warm and pillowy donuts. For 1 kg high-protein flour, use 15 g instant yeast, 15 g salt, 120 g sugar, 4 large eggs (200 g), 400 ml warm milk, and 100 g softened butter. 1) In a bowl, whisk 1 kg flour, 15 g instant yeast, 15 g salt, and 120 g sugar. 2) Beat 4 eggs with 400 ml warm milk (38 C), pour into flour, and mix into a dough. 3) Knead for 10 minutes until smooth, then knead in 100 g soft butter piece by piece until fully absorbed. 4) Cover and proof at 24 C for 90 minutes until doubled. 5) Roll out to 1.5 cm thick, cut rounds, and proof again at 24 C for 45 minutes. 6) Fry in oil at 175 C for 2 minutes per side until golden. Toppings: 1) Classic vanilla bean glaze. 2) Fine caster sugar dusting. Tips: 1) Maintain oil at 175 C to stop oil absorption and greasy crusts. 2) Do not skip the second proof for a full rise. 3) Use room temperature ingredients to keep the dough soft."""

def main():
    # Determine output directory from environment variable or default to /output
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create the output directory if it does not exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Write the recipe exactly as-is to entry.txt
    output_path = os.path.join(output_dir, "entry.txt")
# Gate: entry.txt must be UTF-8, 1-1000 chars, not only whitespace.
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
