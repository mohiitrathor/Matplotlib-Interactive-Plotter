import matplotlib.pyplot as plt
import numpy as np

def input_data():
    listx = []
    listy = []
    size = int(input("Enter no of values: "))

    for i in range(size):
        x_val = int(input("Enter value for x axis: "))
        listx.append(x_val)

    for i in range(size):
        y_val = int(input("Enter value for y axis: "))
        listy.append(y_val)

    return np.array(listx), np.array(listy)

def customization():
    
    line_color = None       
    linestyle = "-"
    marker = None
    linewidth = 1.5
    xlabel = None
    ylabel = None
    title = None
    grid = False
    legends = False

    main_res = input("Do you want any customizations? (Y/N): ").upper()
    if main_res == "Y":

        if input("Change line color? (Y/N): ").upper() == "Y":
            line_color = input("Enter color (red, blue, black etc): ").lower()
        else:
            line_color = np.random.rand(3)

        if input("Change line style? (Y/N): ").upper() == "Y":
            linestyle = input("Enter line style (-, --, -., :): ")

        if input("Add markers? (Y/N): ").upper() == "Y":
            marker = input("Enter marker style (o, v, <, >, etc): ")

        if input("Change line width? (Y/N): ").upper() == "Y":
            linewidth = float(input("Enter line width: "))

        if input("Add labels? (Y/N): ").upper() == "Y":
            xlabel = input("Enter X label: ")
            ylabel = input("Enter Y label: ")

        if input("Add title? (Y/N): ").upper() == "Y":
            title = input("Enter title: ")

        if input("Add grid? (Y/N): ").upper() == "Y":
            grid = True

        if input("Add legends? (Y/N): ").upper() == "Y":
            legends = True

    return line_color, linestyle, marker, linewidth, xlabel, ylabel, title, grid, legends

arrx, arry = input_data()
line_color, linestyle, marker, linewidth, xlabel, ylabel, title, grid, legends = customization()

plt.plot(arrx, arry,
         color=line_color,
         linestyle=linestyle,
         marker=marker,
         linewidth=linewidth,
         label="My Line")

if xlabel and ylabel:
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
if title:
    plt.title(title)
if grid:
    plt.grid(True)
if legends:
    plt.legend()
plt.show()