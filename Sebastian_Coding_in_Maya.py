import maya.cmds as c

def attachCtrls():
    selection = c.ls(sl=True)

    # Generates a list of the selected joint tree by putting the root and its children together
    jntList = c.listRelatives(selection[0], ad=True)
    jntList.append(selection[0])
    jntList = list(reversed(jntList))

    for jnt in jntList:
        # Creates a circle control for every joint (fit with a matching name), matches its transforms to that joint, and rotates it 90 degrees
        nurb = c.circle(n=f"cc_{jnt}")
        c.matchTransform(nurb, jnt, pos=True, rot=True, scl=False)
        c.rotate(90, 0, 0, nurb, r=True)

        # Checks if the joint has a parent joint and gives its control a matching parent control if one exists
        parents = c.listRelatives(jnt, parent=True)
        if parents and c.objExists(f"cc_{parents[0]}"):
            c.parent(nurb, f"cc_{parents[0]}")
        
        # Freezes the transforms on the control, then creates an orient constraint between it and the joint
        c.makeIdentity(nurb, apply=True, translate=True, rotate=True, scale=True)
        c.orientConstraint(nurb, jnt, maintainOffset=True)

def changeColor(value):
    # Grabs the value from the slider and updates the canvas box with it
    value = int(value)
    c.canvas(box, edit=True, rgbValue=(c.colorIndex(value, q=True)))

    # Accesses the slider value variable and updates it with the value obtained from the slider
    global sliderVal
    sliderVal = value

def confirmColor():
    selection = c.ls(sl=True)
    
    # Generates a list of the selected control tree by putting the root and its children together
    ctrlList = c.listRelatives(selection[0], ad=True)
    ctrlList.append(selection[0])
    ctrlList = list(reversed(ctrlList))

    # Goes through each control in the tree and updates its color to the index associated with the slider value variable
    for ctrl in ctrlList:
        c.setAttr(f"{ctrl}.overrideEnabled", 1)
        c.setAttr(f"{ctrl}.overrideRGBColors", 0)
        c.setAttr(f"{ctrl}.overrideColor", sliderVal)

# Creates a basic GUI window framework
window = c.window(title="Joint Control Builder", iconName="JCB", widthHeight=(500,250))
c.columnLayout(adjustableColumn = True)

# Creates a button that refers to the attachCtrls function above and provides instructions
c.text(label="Make sure that you have only the ROOT JOINT of your skeleton selected before creating its controls!", align = "center", wordWrap=True)
c.button(label="Create Controls", command=("attachCtrls()"))

# Creates a set of a color-picking slider and a button that use the changeColor and confirmColor functions above, instructions included
c.text(label="Use the slider to choose a color. Make sure the control you would like to color is selected before applying it. All of its children will adopt the same color.", align = "center", wordWrap=True)
box = c.canvas(rgbValue=(c.colorIndex(0, q=True)))
slider = c.intSlider( min=0, max=31, value=0, step=1, changeCommand=changeColor)
sliderVal = 0
c.button(label="Apply Color", command=("confirmColor()"))

c.showWindow(window)