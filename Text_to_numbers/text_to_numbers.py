def text2Int(text):
    """
    Broad handler to take text input and return numerical output
    :param text: text string representing an integer up to nine-hundred ninety-nine billion
    :return output: integer equivalent of the input text
    """
    valuesDict = {
        "and":         0,
        "one":         1,
        "a":           1,
        "two":         2,
        "three":       3,
        "four":        4,
        "five":        5,
        "six":         6,
        "seven":       7,
        "eight":       8,
        "nine":        9,
        "ten":         10,
        "eleven":      11,
        "twelve":      12,
        "thirteen":    13,
        "fourteen":    14,
        "fifteen":     15,
        "sixteen":     16,
        "seventeen":   17,
        "eighteen":    18,
        "nineteen":    19,
        "twenty":      20,
        "thirty":      30,
        "forty":       40,
        "fifty":       50,
        "sixty":       60,
        "seventy":     70,
        "eighty":      80,
        "ninety":      90
    }
    multipliersDict = {
        "hundred":     100,
        "thousand":    1000,
        "band":        1000,
        "k":           1000,
        "million":     1e6,
        "milly":       1e6,
        "mil":         1e6,
        "mill":        1e6,
        "billion":     1e9,
        "bil":         1e9
    }
    dashlessText = text.replace("-", " ").lower()
    # print(dashlessText)
    textAsList = dashlessText.split(" ")
    ominousCounter = 0
    textAsValuesAndMults = []
    for component in textAsList:
        if component in valuesDict.keys():
            # print(f"{component} is a value ({valuesDict[component]})!")
            textAsValuesAndMults.append((valuesDict[component], "value"))
        elif component in multipliersDict.keys():
            # print(f"{component} is a multiplier ({multipliersDict[component]})!")
            textAsValuesAndMults.append((multipliersDict[component], "multiplier"))
        else:
            print(f"I'm going to fucking kill myself if you misuse this program again.")
            print(f"Offending component: {component}")
            if ominousCounter > 0:
                quit(1)
            ominousCounter += 1
    # print(textAsValuesAndMults)``
    latestSum = 0
    output = 0
    for textTuple in textAsValuesAndMults:
        print(f"Current output: {output}")
        print(f"Current cumulative sum: {latestSum}")
        print(f"Current tuple: {textTuple}")
        if textTuple[1] == "value":
            latestSum += textTuple[0]
        elif textTuple[1] == "multiplier":
            if latestSum > 0:
                output += latestSum * textTuple[0]
            else:
                output *= textTuple[0]
            latestSum = 0
    output += latestSum
    return int(output)

        

if __name__ == "__main__":
    input = input("Please enter a positive integer in text, and I'll return its value! Enter here: ")
    output = text2Int(input)
    print(f"Your number ({input}) is equivalent to {output}!")
    print(f"Your number ({input}) is equivalent to {output:.2g} in scientific notation to two decimal places!")