# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
def Teleport():
    agent.teleport_to_player()

player.on_chat("come", Teleport)

def Forward (steps):
    agent.move(FORWARD, steps)

player.on_chat("fw",Forward)

def Back (steps):
    agent.move(BACK, steps)

player.on_chat("bw",Back)

def Up (steps):
    agent.move(UP, steps)

player.on_chat("uw",Up)

def Down(steps):
    agent.move(DOWN, steps)

player.on_chat("dw",Down)
    
def left():
    agent.turn(LEFT)

player.on_chat("L",left)

def Right():
    agent.turn(RIGHT)

player.on_chat("R",Right)


def MovingSteps():
    agent.move(FORWARD,4)
    agent.turn(LEFT)
    agent.move(FORWARD,4)
    agent.turn(RIGHT)
    agent.move(FORWARD,3)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,1) 
    agent.move(UP,1)
    agent.move(FORWARD,2)
    agent.move(DOWN,1)
    agent.move(FORWARD,1)
    agent.move(DOWN,1)
    agent.move(FORWARD,1)
    agent.move(DOWN,1)

player.on_chat("obby1", MovingSteps)


def choptree (height):
    for i in range (height):
        agent.destroy(FORWARD)
        agent.move(UP, 1)
    agent.move(DOWN, height)

player.on_chat("chop", choptree)


def mineore(length):
    for i in range (length):
        agent.destroy(DOWN)
        agent.move(DOWN, 1)
        agent.destroy(DOWN)
        agent.destroy(FORWARD)
        agent.destroy(LEFT)
        agent.destroy(RIGHT)
        agent.collect_all()
        agent.move(FORWARD,1)

player.on_chat("mine", mineore)

def buildwall(height):
    for i in range(height):
        agent.place(FORWARD)
        agent.move(UP, 1)

    agent.move(DOWN, height) # come back Down
    agent.move(RIGHT, 1)     #ready for next column

player.on_chat ("build", buildwall)