"""
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
Example Test 3 solution (code-with-me-session 2026-2027)
=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
"""

## Import modules

from psychopy import visual, gui, event, core
import time, numpy

## Define parameters

# Number of trials and blocks
nTrials = 8
nBlocks = 4

# Colors
backgroundColor = (0.4275, 0.6863, 0.8745)
textColor = 'black'

# Allowed responses
allowedResp = ['g', 'h', 'j']

# Size of the history text
historyHeight = 0.04 * 2

# List of lists (index with 0, 1, 2, 3 to select block lists)
# red, green, yellow
treeMeans = [[300, 200, 100],       # Block 1
             [200, 100, 300],       # Block 2
             [100, 300, 200],       # Block 3
             [300, 100, 200]]       # Block 4

treeSD = 30 # constant

# Dialogbox
info = {'Participant':1,  
        'Full name': 'brent vernaillen', 
        'Age': 0,
        'Gender': 'Male',
        'Hand preference': ['Right', 'Left', 'Both']}

# Create and present the questions
infoDlg = gui.DlgFromDict(dictionary = info)

## Define components

# Window
win = visual.Window([800, 800], units = 'norm', color = backgroundColor)

# Reusable text stimulus
myText = visual.TextStim(win, text = 'Some text', color = textColor, height = 0.05 * 2)

# The trees
redTree = visual.Circle(win, radius = 0.05 * 2, color = 'red', pos = (-0.6, 0.7))
greenTree = visual.Circle(win, radius = 0.05 * 2, color = 'green', pos = (0, 0.7))
yellowTree = visual.Circle(win, radius = 0.05 * 2, color = 'yellow', pos = (0.6, 0.7))

# The history texts
redHistory = visual.TextStim(win, height = historyHeight, text = "History:\n", pos = (-0.6, 0), color = textColor)
greenHistory = visual.TextStim(win, height = historyHeight, text = "History:\n", pos = (0, 0), color = textColor)
yellowHistory = visual.TextStim(win, height = historyHeight, text = "History:\n", pos = (0.6, 0), color = textColor)

# Define reaction timer
rtClock = core.Clock()

##Define trial matrix

treeColors = numpy.repeat('NONENONENONE', nTrials)
appleWeights = numpy.repeat('NONENONENONE', nTrials)
responseTimes = numpy.repeat('NONENONENONE', nTrials)

# trial matrix for one block of trials
trialMatrix = numpy.column_stack((treeColors, appleWeights, responseTimes))

# Extend it to multiple blocks
trialMatrix = numpy.tile(trialMatrix, (nBlocks, 1))

## Welcome participant

# Welcome
myText.text = f"Welcome {info['Full name'].split(' ')[0].capitalize()}!\n\n\nPress space to continue."
myText.draw()
win.flip()

# Wait for continue
event.waitKeys(keyList = ['space'])

## Block loop

for block in range(nBlocks):
    
    # Announce block start
    myText.text = f"Block {block+1} out of {nBlocks} is about to start\n\n\nPress space to start"
    myText.draw()
    win.flip()
    event.waitKeys(keyList = ['space'])
    
    # Reset histories
    redHistory.text = 'History:\n'
    greenHistory.text = 'History:\n'
    yellowHistory.text = 'History:\n'
    
    # Select this blocks reward structure
    thisBlockMeans = treeMeans[block]
    
    ## Trial loop
    
    for trial in range(nTrials):
        
        ## One trial
        
        # Draw the trees
        redTree.draw()
        greenTree.draw()
        yellowTree.draw()
        
        # Draw the histories
        redHistory.draw()
        greenHistory.draw()
        yellowHistory.draw()
        
        # Draw instructions to respond
        myText.text = "Press G for red, H for green, and J for yellow"
        myText.pos = (0, -0.8)
        myText.height = 0.02 * 2
        myText.draw()
        
        # Present everything and wait for a response
        win.flip()
        
        # Reset the clock at the correct time
        rtClock.reset()
        
        # Wait for a response
        responses = event.waitKeys(keyList = allowedResp)
        
        # Get the reaction time
        thisRT = round(rtClock.getTime()*1000)
        
        # Process response
        if responses[0] == 'g':   # red tree
            thisWeight = round(numpy.random.normal(thisBlockMeans[0], treeSD))
            redHistory.text += str(thisWeight) + '\n'
            chosenTree = 'red'
        
        elif responses[0] == 'h': # green tree
            thisWeight = round(numpy.random.normal(thisBlockMeans[1], treeSD))
            greenHistory.text += str(thisWeight) + '\n'
            chosenTree = 'green'
        
        else:                     # yellow tree
            thisWeight = round(numpy.random.normal(thisBlockMeans[2], treeSD))
            yellowHistory.text += str(thisWeight) + '\n'
            chosenTree = 'yellow'
        
        # Save to trialmatrix
        trialMatrix[trial + block*nTrials, 0] = chosenTree
        trialMatrix[trial + block*nTrials, 1] = thisWeight
        trialMatrix[trial + block*nTrials, 2] = thisRT
    
    # Present the total weight
    # Alternative approach: define a variable at the begining of each block (e.g., totalWeight = 0) and then add
    # thisWeight to it every trial (totalWeight += thisWeight)
    totalWeight = sum([int(x) for x in trialMatrix[block*nTrials: block*nTrials + nTrials, 1]])
    myText.text = f"Congrats, you collected {totalWeight} grams of apples!\n\n\nPress space to continue"
    myText.pos = (0, 0)
    myText.height = 0.04 * 2
    myText.draw()
    win.flip()
    event.waitKeys(keyList = ['space'])

# Check data at the end (after all blocks)
print(trialMatrix)

# Close the window
win.close()