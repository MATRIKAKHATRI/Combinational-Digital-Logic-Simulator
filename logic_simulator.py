import itertools

# ==========================================
# 1. BASIC LOGIC GATE FUNCTIONS
# ==========================================
def AND(a, b):
    return a & b

def OR(a, b):
    return a | b

def NOT(a):
    return 1 if a == 0 else 0

def NAND(a, b):
    return NOT(AND(a, b))

def NOR(a, b):
    return NOT(OR(a, b))

def XOR(a, b):
    return a ^ b

def XNOR(a, b):
    return NOT(XOR(a, b))

def single_gate_truth_table(gate_name, gate_func):
    print(f"\n--- Truth Table for {gate_name} Gate ---")
    print("A | B | Output")
    print("-" * 14)
    for a, b in itertools.product(range(2), repeat=2):
        print(f"{a} | {b} |   {gate_func(a, b)}")

# ==========================================
# 2. ARITHMETIC CIRCUITS (Adders & Subtractors)
# ==========================================
def half_adder():
    print("\n--- Truth Table for Half Adder ---")
    print("A | B | Sum | Carry")
    print("-" * 19)
    for a, b in itertools.product(range(2), repeat=2):
        s = XOR(a, b)
        c = AND(a, b)
        print(f"{a} | {b} |  {s}  |   {c}")

def full_adder():
    print("\n--- Truth Table for Full Adder ---")
    print("A | B | Cin | Sum | Cout")
    print("-" * 24)
    for a, b, cin in itertools.product(range(2), repeat=3):
        s = XOR(XOR(a, b), cin)
        cout = OR(AND(a, b), AND(cin, XOR(a, b)))
        print(f"{a} | {b} |  {cin}  |  {s}  |  {cout}")

def half_subtractor():
    print("\n--- Truth Table for Half Subtractor ---")
    print("A | B | Diff | Borrow")
    print("-" * 21)
    for a, b in itertools.product(range(2), repeat=2):
        diff = XOR(a, b)
        borrow = AND(NOT(a), b)
        print(f"{a} | {b} |  {diff}   |   {borrow}")

def full_subtractor():
    print("\n--- Truth Table for Full Subtractor ---")
    print("A | B | Bin | Diff | Bout")
    print("-" * 25)
    for a, b, bin_in in itertools.product(range(2), repeat=3):
        diff = XOR(XOR(a, b), bin_in)
        bout = OR(AND(NOT(a), b), AND(bin_in, NOT(XOR(a, b))))
        print(f"{a} | {b} |  {bin_in}  |  {diff}   |  {bout}")

# ==========================================
# 3. MULTIPLEXER (2:1, 4:1, 8:1)
# ==========================================
def multiplexer_menu():
    print("\nSelect Multiplexer Size:")
    print("1. 2:1 MUX (1 Select line, 2 Data inputs)")
    print("2. 4:1 MUX (2 Select lines, 4 Data inputs)")
    print("3. 8:1 MUX (3 Select lines, 8 Data inputs)")
    choice = input("Enter choice (1-3): ")

    size_map = {'1': (1, 2), '2': (2, 4), '3': (3, 8)}
    if choice not in size_map:
        print("Invalid MUX selection!")
        return

    num_sel, num_data = size_map[choice]
    print(f"\n--- Truth Table for {num_data}:1 Multiplexer ---")
    
    # Header formatting
    sel_headers = [f"S{i}" for i in range(num_sel - 1, -1, -1)]
    data_headers = [f"I{i}" for i in range(num_data)]
    header = " | ".join(sel_headers) + " || " + " ".join(data_headers) + " | Output (Y)"
    print(header)
    print("-" * len(header))

    # Note: 8:1 MUX has 2^(3+8) = 2048 rows! We print a compact functional table for 8:1
    if num_data == 8:
        print("(Showing functional select-line routing table for 8:1 MUX)")
        for sel_bits in itertools.product(range(2), repeat=num_sel):
            selected_index = int("".join(map(str, sel_bits)), 2)
            sel_str = "  | ".join(map(str, sel_bits))
            print(f" {sel_str}  || Routed Output Y = I{selected_index}")
    else:
        for bits in itertools.product(range(2), repeat=num_sel + num_data):
            sel_bits = bits[:num_sel]
            data_bits = bits[num_sel:]
            # Convert binary select lines to decimal index
            selected_index = int("".join(map(str, sel_bits)), 2)
            y = data_bits[selected_index]

            sel_str = "  | ".join(map(str, sel_bits))
            data_str = "  ".join(map(str, data_bits))
            print(f" {sel_str}  || {data_str}  |     {y}")

# ==========================================
# 4. DEMULTIPLEXER (1:2, 1:4, 1:8)
# ==========================================
def demultiplexer_menu():
    print("\nSelect Demultiplexer Size:")
    print("1. 1:2 DMUX (1 Select line, 2 Outputs)")
    print("2. 1:4 DMUX (2 Select lines, 4 Outputs)")
    print("3. 1:8 DMUX (3 Select lines, 8 Outputs)")
    choice = input("Enter choice (1-3): ")

    size_map = {'1': (1, 2), '2': (2, 4), '3': (3, 8)}
    if choice not in size_map:
        print("Invalid DMUX selection!")
        return

    num_sel, num_out = size_map[choice]
    print(f"\n--- Truth Table for 1:{num_out} Demultiplexer ---")

    sel_headers = [f"S{i}" for i in range(num_sel - 1, -1, -1)]
    out_headers = [f"Y{i}" for i in range(num_out)]
    header = "Din | " + " | ".join(sel_headers) + " || " + " | ".join(out_headers)
    print(header)
    print("-" * len(header))

    for bits in itertools.product(range(2), repeat=1 + num_sel):
        din = bits[0]
        sel_bits = bits[1:]
        selected_index = int("".join(map(str, sel_bits)), 2)

        outputs = [0] * num_out
        outputs[selected_index] = din

        sel_str = "  | ".join(map(str, sel_bits))
        out_str = "  | ".join(map(str, outputs))
        print(f" {din}  |  {sel_str}  ||  {out_str}")

# ==========================================
# 5. ENCODER (4:2 & 8:3)
# ==========================================
def encoder_menu():
    print("\nSelect Encoder Size:")
    print("1. 4:2 Binary Encoder")
    print("2. 8:3 Binary Encoder")
    choice = input("Enter choice (1-2): ")

    if choice == '1':
        num_in, num_out = 4, 2
    elif choice == '2':
        num_in, num_out = 8, 3
    else:
        print("Invalid Encoder selection!")
        return

    print(f"\n--- Truth Table for {num_in}:{num_out} Binary Encoder ---")
    in_headers = [f"D{i}" for i in range(num_in - 1, -1, -1)]
    out_headers = [f"Y{i}" for i in range(num_out - 1, -1, -1)]
    header = " | ".join(in_headers) + " || " + " | ".join(out_headers)
    print(header)
    print("-" * len(header))

    # Active-high single-bit valid inputs
    for active_line in range(num_in):
        inputs = [0] * num_in
        # Place 1 at the corresponding active input line (MSB to LSB order)
        inputs[num_in - 1 - active_line] = 1
        
        # Convert active line index to binary output
        bin_out = format(active_line, f'0{num_out}b')
        in_str = "  | ".join(map(str, inputs))
        out_str = "  | ".join(bin_out)
        print(f" {in_str}  ||  {out_str}")

# ==========================================
# 6. DECODER (2:4 & 3:8)
# ==========================================
def decoder_menu():
    print("\nSelect Decoder Size:")
    print("1. 2:4 Binary Decoder")
    print("2. 3:8 Binary Decoder")
    choice = input("Enter choice (1-2): ")

    if choice == '1':
        num_in, num_out = 2, 4
    elif choice == '2':
        num_in, num_out = 3, 8
    else:
        print("Invalid Decoder selection!")
        return

    print(f"\n--- Truth Table for {num_in}:{num_out} Binary Decoder ---")
    in_headers = [f"A{i}" for i in range(num_in - 1, -1, -1)]
    out_headers = [f"Y{i}" for i in range(num_out)]
    header = " | ".join(in_headers) + " || " + " | ".join(out_headers)
    print(header)
    print("-" * len(header))

    for in_bits in itertools.product(range(2), repeat=num_in):
        active_out = int("".join(map(str, in_bits)), 2)
        outputs = [0] * num_out
        outputs[active_out] = 1

        in_str = "  | ".join(map(str, in_bits))
        out_str = "  | ".join(map(str, outputs))
        print(f" {in_str}  ||  {out_str}")

# ==========================================
# 7. MAIN INTERACTIVE MENU
# ==========================================
def main():
    while True:
        print("\n==========================================")
        print("  DIGITAL LOGIC & COMBINATIONAL SIMULATOR ")
        print("==========================================")
        print("1. Basic Logic Gates (AND, OR, NAND, NOR, XOR, XNOR)")
        print("2. Half Adder")
        print("3. Full Adder")
        print("4. Half Subtractor")
        print("5. Full Subtractor")
        print("6. Multiplexer (2:1, 4:1, 8:1 MUX)")
        print("7. Demultiplexer (1:2, 1:4, 1:8 DMUX)")
        print("8. Binary Encoder (4:2, 8:3)")
        print("9. Binary Decoder (2:4, 3:8)")
        print("0. Exit")
        
        choice = input("\nEnter your choice (0-9): ")
        
        if choice == '1':
            gates = {
                "AND": AND, "OR": OR, "NAND": NAND,
                "NOR": NOR, "XOR": XOR, "XNOR": XNOR
            }
            gate = input("Enter gate name (AND/OR/NAND/NOR/XOR/XNOR): ").upper()
            if gate in gates:
                single_gate_truth_table(gate, gates[gate])
            else:
                print("Invalid gate name!")
        elif choice == '2':
            half_adder()
        elif choice == '3':
            full_adder()
        elif choice == '4':
            half_subtractor()
        elif choice == '5':
            full_subtractor()
        elif choice == '6':
            multiplexer_menu()
        elif choice == '7':
            demultiplexer_menu()
        elif choice == '8':
            encoder_menu()
        elif choice == '9':
            decoder_menu()
        elif choice == '0':
            print("Exiting Simulator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 9.")

if __name__ == "__main__":
    main()
