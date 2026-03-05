import math

def extract_parameters(recurrence):
    recurrence = recurrence.replace(" ", "")

    if not recurrence.startswith("T(n)="):
        raise ValueError("Recurrence must start with T(n)=")

    right = recurrence.split("=")[1]

    if "T(" not in right or "/" not in right:
        raise ValueError("Invalid recurrence structure")

    a = int(right.split("T(")[0])

    inside = right.split("T(")[1]
    b = int(inside.split("/")[1].split(")")[0])

    if "+" in right:
        f_part = right.split("+")[1]
    else:
        f_part = "0"

    return a, b, f_part


def get_polynomial_degree(f_part):

    if "n^" in f_part:
        return int(f_part.split("^")[1])

    elif "n" in f_part:
        return 1

    elif f_part.isdigit():
        return 0

    else:
        return None


def master_theorem(a, b, f_part):

    log_value = math.log(a) / math.log(b)
    k = get_polynomial_degree(f_part)

    if k is None:
        return "Master's Theorem cannot be applied (unsupported f(n))."

    epsilon = 1e-6
    result = ""

    result += f"log_b(a) = {log_value:.4f}\n"
    result += f"Degree of f(n) = {k}\n\n"

    if k < log_value - epsilon:
        result += "Case 1 applies.\n"
        result += f"T(n) = Θ(n^{log_value:.2f})"

    elif abs(k - log_value) < epsilon:
        result += "Case 2 applies.\n"
        result += f"Final Time complexity = Θ(n^{k} log n)"

    else:
        result += "Case 3 applies.\n"
        result += f"T(n) = Θ(n^{k})"

    return result


def main():

    recurrence = input("Enter recurrence : ")

    try:
        a, b, f_part = extract_parameters(recurrence)

        output = ""
        output += "Extracted Parameters:\n"
        output += f"a = {a}\n"
        output += f"b = {b}\n"
        output += f"f(n) = {f_part}\n\n"

        output += "Applying Master's Theorem:\n"
        output += master_theorem(a, b, f_part)

        print("\n" + output)

        with open("master_output.txt", "w", encoding="utf-8") as file:
            file.write(output)

        print("\nOutput saved to master_output.txt")

    except ValueError as e:
        print("Invalid recurrence format.")
        print("Reason:", e)


main()