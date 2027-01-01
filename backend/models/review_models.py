# Transformer Performance Analysis

print("\n--- Model Performance Analysis ---")

for name, model in results.items():
    losses = model["loss"]

    initial_loss = losses[0][0]
    final_loss = losses[-1][0]
    validation_loss = losses[-1][1]

    reduction = (
        (initial_loss - final_loss) / initial_loss
    ) * 100 if initial_loss else 0

    gap = validation_loss - final_loss

    print(f"\nModel: {name.upper()}")
    print(f"Initial Training Loss: {initial_loss:.5f}")
    print(f"Final Training Loss: {final_loss:.5f}")
    print(f"Validation Loss: {validation_loss:.5f}")
    print(f"Loss Reduction: {reduction:.2f}%")
    print(f"Generalization Gap: {gap:.5f}")
    print(f"Exact Match: {model['exact'] * 100:.2f}%")
