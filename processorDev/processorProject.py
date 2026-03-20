import itertools

def fetchVariables(n):

    varsList = []

    for i in range(n):

        if i < 26:
            varsList.append(chr(ord('A') + i))
        else:
            varsList.append("X" + str(i))

    return varsList

def comboGenerator(n):

    return list(itertools.product([0,1], repeat=n))


def truthTableInput(n):

    combinations = comboGenerator(n)

    table = {}

    print("\nEnter the output value (0 or 1) for each input combination:\n")

    for combo in combinations:

        while True:

            value = input(str(combo) + " -> ")

            if value in ["0","1"]:

                table[combo] = int(value)

                break

            else:

                print("Please enter 0 or 1")

    return table

def truthTablePrinter(table, variables):

    print("\nTruth Table")

    header = " ".join(variables) + " | F"

    print(header)

    print("-" * len(header))

    for combo,value in table.items():

        row = " ".join(str(x) for x in combo)

        print(row + " | " + str(value))

def getMinimumTerms(table):

    minimumTerms = []

    for i,(combo,value) in enumerate(table.items()):

        if value == 1:

            minimumTerms.append(i)

    return minimumTerms

def getMaximumTerms(table):

    maximumTerms = []

    for i,(combo,value) in enumerate(table.items()):

        if value == 0:

            maximumTerms.append(i)

    return maximumTerms

def sumOfProducts(table, variables):

    terms = []

    for combo,value in table.items():

        if value == 1:

            term = ""

            for var,bit in zip(variables,combo):

                if bit == 0:
                    term += var + "'"
                else:
                    term += var

            terms.append(term)

    if len(terms) == 0:
        return "0"

    return " + ".join(terms)

def productOfSums(table, variables):

    terms = []

    for combo,value in table.items():

        if value == 0:

            pieces = []

            for var,bit in zip(variables,combo):

                if bit == 1:
                    pieces.append(var + "'")
                else:
                    pieces.append(var)

            term = "(" + " + ".join(pieces) + ")"

            terms.append(term)

    if len(terms) == 0:
        return "1"

    return "".join(terms)

def kmapGenerator(n, table):

    values = list(table.values())

    if n == 2:

        kmap = [
            [values[0], values[1]],
            [values[2], values[3]]
        ]

    elif n == 3:

        kmap = [
            [values[0], values[1]],
            [values[2], values[3]],
            [values[6], values[7]],
            [values[4], values[5]]
        ]

    elif n == 4:

        kmap = [
            [values[0], values[1], values[3], values[2]],
            [values[4], values[5], values[7], values[6]],
            [values[12], values[13], values[15], values[14]],
            [values[8], values[9], values[11], values[10]]
        ]

    else:

        kmap = None

    return kmap

def kmapPrinter(kmap):

    print("\nK-Map")

    for row in kmap:

        print(row)

def groupMaker(terms):

    groups = []

    for t in terms:

        groups.append([t])

    return groups

def simplify(terms, mode):

    if len(terms) == 0:

        return "0"

    if mode == "SOP":

        return " + ".join("m"+str(t) for t in terms)

    else:

        return " * ".join("M"+str(t) for t in terms)

def validation(table, minterms):

    combos = list(table.keys())

    for i,combo in enumerate(combos):

        original = table[combo]

        if i in minterms:
            calc = 1
        else:
            calc = 0

        if original != calc:
            return "FAIL"

    return "PASS"

def main():

    print("Truth Table to Boolean Expression and K-Map Simplifier\n")

    while True:

        try:

            n = int(input("Enter number of variables (>=2): "))

            if n >= 2:
                break

            else:
                print("Must be at least 2 variables")

        except:

            print("Invalid input")

    variables = fetchVariables(n)

    table = truthTableInput(n)

    truthTablePrinter(table, variables)

    
    print("\nChoose your expression type(choose 1 or 2)")

    print("(1)Sum of Products (SOP)")

    print("(2)Product of Sums (POS)")

    while True:

        choice = input("Enter 1 or 2: ")

        if choice in ["1","2"]:
            break
        else:
            print("Invalid selection")

    
    if choice == "1":

        mode = "SOP"

        equation = sumOfProducts(table, variables)

        terms = getMinimumTerms(table)

        print("\nCanonical SOP Equation")

        print("F =", equation)

        print("\nMinterm List")

        print("m =", terms)

    else:

        mode = "POS"

        equation = productOfSums(table, variables)

        terms = getMaximumTerms(table)

        print("\nCanonical POS Equation")

        print("F =", equation)

        print("\nMaxterm List")

        print("M =", terms)

    
    print("\nK-Map Grouping")

    if n <= 4:

        kmap = kmapGenerator(n, table)

        kmapPrinter(kmap)

        groups = groupMaker(terms)

        print("\nGroups")

        print(groups)

    else:

        print("K-Maps only supported for 2 to 4 variables")

    
    simplified = simplify(terms, mode)

    print("\nSimplified Boolean Expression")

    print("F =", simplified)

    
    minterms = getMinimumTerms(table)

    result = validation(table, minterms)

    print("\nValidation Result:", result)


if __name__ == "__main__":

    main()