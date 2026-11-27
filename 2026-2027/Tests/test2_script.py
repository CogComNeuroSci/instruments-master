# Test 2
# Import modules
from psychopy import visual, clock, core
import numpy as np
import time, random

# Initialise components
# Assume participant's name
# Set fixed values too (response)

participant_Name = 'arthur dent'
fixedResponse = 'g'
nrStims = 4

# Visual components

sizeStim = 0.02*10

win = visual.Window(fullscr = False, size = [700, 700], color = 'white', units = "norm")
circle = visual.Circle(win, size = sizeStim, color = 'orange')

# Message texts

welcomeText = visual.TextStim(win, text = f'Welcome to the experiment {participant_Name.title()}! \n In this task, you will see a target among distractors. Both target and distractors are circles, with the target being grey and the distractors being black. \n\n The target position will change in each trial. Your task is to say in what position the target appears using the keyboard. \n\n If the target appears in the top-left corner, press "d"; if it appears in the bottom-left corner, press "g"; if it appears in the bottom-right corner, press "j", and if it appears in the top-right corner, press "l".\n If you have understood the instructions, press SPACEBAR to start.', color = 'black')
breakText = visual.TextStim(win, text = f'Placeholder', color = 'black')
goodbyeText = visual.TextStim(win, text ='That is the end of the experiment! \n\n To close the experiment, press the SPACEBAR.', color = 'black')
feedbackText = visual.TextStim(win, text = 'Placeholder for feedback', color = 'black')
countDownFixCross = visual.TextStim(win, text = '+', color = 'black')
countDownNumber = visual.TextStim(win, text = 'Placeholder', color = 'red', pos = (0, -.25))

# Timing components

feedbackTime = .5
countdownTime = .2
fixedRT = .3
welcomeGoodbyeTime = 1

# Experiment matrix
# As per the instructions, the only requirement is that all conditions are presented in the study
# This is already coded for block

n_Trials = 24
n_Blocks = 2
n_TrialsPerBlock = n_Trials/n_Blocks

# This experiment has only one condition with four levels
# One level (top-right) is more likely that the others
# The positions in this experiment are
# Top-left == (-.5, .5)
# Top-right ==  (.5, .5)
# Bottom-left == (-.5, -.5)
# Bottom-right == (.5, -.5)

possiblePositions = ['top-right', 'top-left', 'bottom-right', 'bottom-left']
positionTarget = np.random.choice(possiblePositions, n_Trials, p = [.7, .1, .1, .1])

# Calculate the correct response

corAns = np.copy(positionTarget) # you could have also done 
corAns[corAns == 'top-right'] = 'l'
corAns[corAns == 'top-left'] = 'd'
corAns[corAns == 'bottom-right'] = 'j'
corAns[corAns == 'bottom-left'] = 'g'

# Note that I started like so because corAns is a string, so any changes that 
# I needed the original array to also contain strings

# For target position
# You could leave it as such, and then use if-else statements in the trial loop to set the position
# Alternative, we can already recode positionTarget here
# Since I know the position in possiblePositions
# I am going to change these values so that it becomes an index

positionTarget[positionTarget == 'top-right'] = 0
positionTarget[positionTarget == 'top-left',] = 1
positionTarget[positionTarget == 'bottom-right'] = 2
positionTarget[positionTarget == 'bottom-left'] = 3

# I also need to change the OG array

possiblePositions = [(-.5, .5), (.5, .5),  (-.5, -.5), (.5, -.5)]

# We also need to initialize arrays for (1) actual response [which is fixed]
# (2) Accuracy
# (3) Countdown

countdownValue = np.repeat(-99.9, n_Trials)
accuracy = np.repeat(-99, n_Trials)
actualResponse = np.repeat(fixedResponse, n_Trials)

# Create the matrix

trialMatrix = np.column_stack([positionTarget, corAns,actualResponse, accuracy, countdownValue])

# Print the matrix as per the instructions

print(trialMatrix)

# Start the experiment
# Welcome screen

welcomeText.draw()
win.flip()
time.sleep(welcomeGoodbyeTime)

# Trial loop
# For loop to interate through the matrix
# NB: The loop should break at trial 12 (11) for the break screen

for block in range(n_Blocks):
    
    # Array to store RTs
    
    accThisBlock = np.array([])
    
    for trial in range(int(n_TrialsPerBlock)):
        
        trial_Nr = int(block*n_TrialsPerBlock + trial) # To be able to index the trial matrix
    
        # The instructions are as follows:
        # 1. Draw a randon number for the countdown
        
        thisTrial_countdownNr = random.randint(5, 15) # We also want to be able to get 15!
        
        # Draw it with the fixation cross
        
        for nr in range(thisTrial_countdownNr):
            countDownNumber.text = f'{thisTrial_countdownNr - nr}' # to have a countdown, else it's a countup
            countDownFixCross.draw()
            countDownNumber.draw()
            win.flip()
            time.sleep(countdownTime)
        
        # After the countdown, the stimuli is shown
        
        for stim in range(nrStims): 
            # The trick here is that stim will also match the indices for the positions in possiblePositions
            # Draw the target
            if stim == int(trialMatrix[trial_Nr, 0]):
                circle.color = 'grey'
                # Now we need to determine the position
                # There are different ways to approach this task, which in turn depend on how the position was saved in the matrix
                # In this solution, the value stored in the matrix is an index that I can use for the array that has all possible positions
                circle.pos = possiblePositions[int(trialMatrix[trial_Nr, 0])]
                circle.draw()
            else:
                circle.color = 'black'
                circle.pos = possiblePositions[stim]
                circle.draw()
        
        # Flip the window
        win.flip()
        
        # Wait
        time.sleep(fixedRT)
        
        # We need to do a couple of things now
        # First, check if participants response is the actual response
        # Display feedback
        # Store their response, their accuracy and the countdown number
        
        thisTrialAccuracy = trialMatrix[trial_Nr, 1] == fixedResponse
        trialMatrix[trial_Nr, 2] = fixedResponse
        trialMatrix[trial_Nr, 3] = thisTrialAccuracy
        trialMatrix[trial_Nr, 4] = thisTrial_countdownNr
        
        # Store accuracy information for the end of the block
        
        accThisBlock = np.append(accThisBlock, thisTrialAccuracy)
        
        if thisTrialAccuracy: # then it was a correct trial
            feedbackText.text = 'Well done!'
        else:
            feedbackText.text = 'Wrong response!'
        
        feedbackText.draw()
        win.flip()
        time.sleep(feedbackTime)
                
        
    # At the end of each block, display feedback
    
    avg_Acc = np.mean(accThisBlock)
    if block == 0: # As per the instructions, the text changes depending on what block we're in
        breakText.text = f'You are in the middle of the experiment! \n You can take a break now! \n\n Your average accuracy in this block is {avg_Acc:.2f}%.'
    else:
        breakText.text = f'Your average accuracy in this block is {avg_Acc:.2f}%.'
    breakText.draw()
    win.flip()
    time.sleep(welcomeGoodbyeTime)
    
# Say goodbye to the participant
# Print the trialMatrix with the new information

print(trialMatrix)

goodbyeText.draw()
win.flip()
time.sleep(welcomeGoodbyeTime)

# Close PsychoPy

win.close()