
import copy

# Define ANSI escape codes for colors
class Colors:
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BLACK = '\033[90m'

class Suduko:
    length = 9
    box = 3
    numbers = ['1','2','3','4','5','6','7','8','9']

# class Suduko:
#     length = 16
#     box = 4
#     numbers = ['0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f']


def getFileContents(fileName):
    with open(fileName) as file:
        data = []
        for line in file:
            data.append(list(line.strip().replace('*',' ')))
    return data

lastBoardState = []
lastBoardInit = False
def initLastBoardState(data):
    global lastBoardState
    global lastBoardInit
    lastBoardState = copy.deepcopy(data)
    lastBoardInit = True

def printPuzzleState(data):
    if not lastBoardInit:
        initLastBoardState(data)
    global lastBoardState
    print()
    for idx, row in enumerate(data):
        line = []
        if idx%Suduko.box == 0 and idx != 0:
            print(f'{Colors.CYAN}- - - - - - - - - - -{Colors.RESET}')
        for jdx in range(len(row)):
            if jdx%Suduko.box == 0 and jdx != 0:
                line.append(f'{Colors.CYAN}|{Colors.RESET}')
            if row[jdx] == lastBoardState[idx][jdx]:
                line.append(row[jdx])
            else:
                line.append(f'{Colors.RED}{row[jdx]}{Colors.RESET}')
        joinedList = ' '.join(line)
        print(f'{joinedList}')
    print()
    lastBoardState = copy.deepcopy(data)


def printPossiblities(possibilities):
    for poss in possibilities:
        print(poss[1], poss[2], poss[0])



def removeElement(notExist, element):
    if element != ' ':
        try:
            notExist.remove(element)
        except ValueError:
            pass


def elementsNotInBox(data, box_i, box_j, notExist):
    for idx in range(Suduko.box):
        for jdx in range(Suduko.box):
            element = data[Suduko.box*box_i + idx][Suduko.box*box_j + jdx]
            removeElement(notExist, element)
    return notExist


def elementsNotInRowColumn(data, row_i, col_j, notExist):
    # rows first
    for element in data[row_i]:
        removeElement(notExist, element)
    # then column
    for row in data:
        removeElement(notExist, row[col_j])
    return notExist

saveBoardState = []
otherOption = []
otherOptionIdx = []

def solveBoard(data):
    global saveBoardState
    global otherOption
    global otherOptionIdx

    possibilities = []
    # determine avaliable numbers for every square
    for idx in range(Suduko.length):
        for jdx in range(Suduko.length):
            # if empty, determine possiblities
            if data[idx][jdx] == ' ':
                if idx == 2 and jdx == 3:
                    a = 1
                notExist = Suduko.numbers.copy()
                elementsNotInBox(data, idx//Suduko.box, jdx//Suduko.box, notExist)
                elementsNotInRowColumn(data, idx, jdx, notExist)
                possibilities.append([notExist, idx, jdx])
    # printPossiblities(possibilities)

    # End of puzzle:
    if len(possibilities) == 0:
        return True

    # get first row of the possiblities to perform actions on.
    possOptions = [row[0] for row in possibilities]
    minPossibilities = min(possOptions, key=len)
    # if min length is greater than 1, guess and save state for back propigation
    if len(minPossibilities) == 3:
        printPossiblities(possibilities)
        print('Error: Not accounted for min possiblities greater than 2')
        return True
    elif len(minPossibilities) == 2:
        # Save the state of the board for later
        saveBoardState.append(copy.deepcopy(data))
        index = possOptions.index(minPossibilities)
        otherOptionIdx.append([possibilities[index][1], possibilities[index][2]])
        otherOption.append(minPossibilities[1])
        # Guess the first possiblity
        data[otherOptionIdx[-1][0]][otherOptionIdx[-1][1]] = minPossibilities[0]
    elif len(minPossibilities) == 1:
        for poss in possibilities:
            if len(poss[0]) == 1:
                # Check if the last inserted number affects the next
                notExist = Suduko.numbers.copy()
                elementsNotInBox(data, poss[1]//Suduko.box, poss[2]//Suduko.box, notExist)
                if poss[0][0] in notExist:
                    data[poss[1]][poss[2]] = poss[0][0]

    elif len(minPossibilities) == 0:
        # Go back: failed guess
        data.clear()
        data.extend(copy.deepcopy(saveBoardState[-1]))
        data[otherOptionIdx[-1][0]][otherOptionIdx[-1][1]] = otherOption[-1]
        # Delete save states
        saveBoardState.pop()
        otherOptionIdx.pop()
        otherOption.pop()
    
    return False
    


if __name__ == "__main__":
    fileName = "puzzle5.txt"
    data = getFileContents(fileName)
    i = 0
    state = False
    while not state:
        print(f'### STEP {i}')
        printPuzzleState(data)
        state = solveBoard(data)
        i += 1
        if (i > 40):
            print('FINISHED EARLY')
            break
    
    print('TaDa')
    # data[0][1] = '2'
    # printPuzzleState(data)
    # # what could be in centre square of puzzle?
    # row_dx = 5
    # col_dx = 3
    # notExist = elementsNotInBox(data, row_dx//Suduko.box, col_dx//Suduko.box, Suduko.numbers)
    # notExist = elementsNotInRowColumn(data, row_dx, col_dx, notExist)
    # print(notExist)