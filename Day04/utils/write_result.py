def write_result(predictions, filename):
    with open(filename, "w") as f:
        for p in predictions:
            f.write(f"{p}\n")