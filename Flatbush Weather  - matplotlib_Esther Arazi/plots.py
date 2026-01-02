# This program prints plot and bar graphs to screen, and calculates the
# highest value, lowest value of each graph, and the difference.

import matplotlib.pyplot as plt
COLORS = ('#355070', '#6d597a','#b56576', '#e56b6f', '#eaac8b') # the colors used in each graph

#Globals
months = []
record_high = []
record_low = []
avg_snow = []


def avg_high_temps_bar_graph():

    """
    This functions reads in the 'weather_data_flatbush.csv' file and store the data into lists,
    to later use the information to create a graph of the Average High Temperature in Flatbush in
    degrees Fahrenheit.
    """

    avg_high = []
    avg_low = []
    rainfall = []

    with open('weather_data_flatbush.csv','r') as f: #reads in the file
        line = f.readline().strip(',')
        for line in f:
            if line != '':
                mon = line.split(',')[0].strip() # Separates the information of each tuple into a list
                avg_h = line.split(',')[1].strip()
                avg_l = line.split(',')[2].strip()
                precip = line.split(',')[3].strip()

            months.append(mon)
            avg_high.append(int(avg_h))
            avg_low.append(int(avg_l))
            rainfall.append(float(precip))


#---------Bar Chart--------

    left_edge = [0, 10, 20, 30, 40, 50 ,60 ,70 ,80, 90 ,100, 110] # start from the left side of the graph,
                                                                  # the amount of bars

    plt.title('Average High Temperatures in Flatbush (in °F)') # title of the graph
    plt.xlabel('Months')
    plt.ylabel('Average High Temperatures')
    #plt.grid(True) - looks nicer without the grid (for a bar chart)
    plt.xticks(ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
               labels=months)
    plt.yticks([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50 ,55, 60, 65, 70, 75, 80, 85],
               ['0°F', '', '10°F', '', '20°F', '', '30°F', '','40°F', '', '50°F', '', '60°F','','70°F', '', '80°F', ''])

    bar_width = 8

    plt.bar(left_edge, avg_high, bar_width, color=COLORS)

    # Prints to screen the highest value, the lowest value, and the difference.
    print(f'Average High Temperatures in Flatbush (in °F):\n'          
          f'Highest Value: {months[avg_high.index(max(avg_high))]} - {max(avg_high)}°F\n'
          f'Lowest Value: {months[avg_high.index(min(avg_high))]} - {min(avg_high)}°F\n'
          f'Difference: {max(avg_high)-min(avg_high)}°F\n')

    plt.show()


def highs_lows_temp():

    """
    This functions reads in the 'flatbush_extremes.csv' file and store the data into lists,
    to later use the information for three graphs. Additionally, makes a plot graph to show
    the highest and lowest extreme temperatures in each month, in Flatbush.
    """

    with open('flatbush_extremes.csv', 'r') as f:
        line = f.readline().strip(',')
        for line in f:
            if line != '':
                rec_h = line.split(',')[1].strip()
                rec_l = line.split(',')[2].strip()
                snow = line.split(',')[3].strip()

            # numeric values = convert to int or float (when needed)
            record_high.append(int(rec_h))
            record_low.append(int(rec_l))
            avg_snow.append(float(snow))

        x_coords = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55]

        plt.plot(x_coords, record_high, marker='o', color = COLORS[0])
        plt.plot(x_coords, record_low, marker='o',  color = COLORS[2])

        plt.title('Extreme Temperatures in Flatbush (in °F)')
        plt.xlabel('Months')
        plt.ylabel('Record High and Low Temperatures (in °F)')
        plt.grid(True)

        plt.xticks(ticks=[0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55],
                   labels=months)
        plt.yticks([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105],
                   ['0°F', '', '10°F','', '20°F', '', '30°F', '', '40°F', '', '50°F', '', '60°F', '', '70°F',
                    '', '80°F', '', '90°F', '', '100°F', ''])


        print(f'Extreme Temperatures in Flatbush (in °F):\n'
              f'Record High Temp.:\nHighest Value: {months[record_high.index(max(record_high))]} - {max(record_high)}°F\n'
              f'Lowest Value: {months[record_high.index(min(record_high))]} - {min(record_high)}°F\n'
              f'Difference: {max(record_high) - min(record_high)}°F\n')
        print(f'Record Low Temp.:\nHighest Value: {months[record_low.index(max(record_low))]} - {max(record_low)}°F\n'
              f'Lowest Value: {months[record_low.index(min(record_low))]} - {min(record_low)}°F\n'
              f'Difference: {max(record_low)-min(record_low)}°F\n')

        plt.show()


def avg_snowfall_bar_graph():

    """
    This function prints a bar chart to screen of the average snow fall in each month, in Flatbush.
    """

    left_edge = [0, 10, 20, 30, 40, 50 ,60 ,70 ,80, 90 ,100, 110] # start from the left side of the graph

    plt.title('Average Snowfall in Flatbush (in Inches)')
    plt.xlabel('Months')
    plt.ylabel('Average Snowfall')
    #plt.grid(True) - looks nicer without the grid (for a bar chart)
    plt.xticks(ticks=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
               labels=months)
    plt.yticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0 ,5.5, 6.0, 6.5, 7.0, 7.5],
               ['', '0.5 in.', '', '1.5 in.', '', '2.5 in.', '', '3.5 in.', '',
                '4.5 in.', '' ,'5.5 in.', '', '6.5 in.' , '', '7.5 in.'])

    bar_width = 8

    plt.bar(left_edge, avg_snow, bar_width, color=COLORS)

    print(f'Average Snowfall in Flatbush (in Inches):\n'
          f'Highest Value: {months[avg_snow.index(max(avg_snow))]} - {max(avg_snow)}in.\n'
          f'Lowest Value: {months[avg_snow.index(min(avg_snow))]} - {min(avg_snow)}in.\n'
          f'Difference: {max(avg_snow)-min(avg_snow)}in.\n')

    plt.show()


def largest_temp_range_graph():

    """
    This function prints to screen a plot graph showing the ranges in temperature in each month
    in Flatbush.
    """

    global record_low, record_high, months

    # creates a list ranges by subtraction the highest number from the lowest.
    temp_range = [record_high - record_low for record_high, record_low in zip(record_high, record_low)]

    x_coords = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55]

    plt.plot(x_coords, temp_range, marker='o',color=COLORS[3])

    plt.title('Record Temperature Ranges (in °F)')
    plt.xlabel('Months')
    plt.ylabel('Temperatures Ranges (in °F)')
    plt.grid(True)

    plt.xticks(ticks=[0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55],
               labels=months)
    plt.yticks([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105],
               ['0°F', '', '10°F', '', '20°F', '', '30°F', '', '40°F', '', '50°F', '', '60°F', '', '70°F', '', '80°F',
                '', '90°F', '', '100°F', ''])

    # Prints to screen the month with the highest range.
    print(f'{months[temp_range.index(max(temp_range))]} has the largest temperature range of {max(temp_range)}°F.')

    print(f'Record Temperature Ranges (in °F):\n'
          f'Highest Value: {months[temp_range.index(max(temp_range))]} - {max(temp_range)}°F\n'
          f'Lowest Value: {months[temp_range.index(min(temp_range))]} - {min(temp_range)}°F\n'
          f'Difference: {max(temp_range)-min(temp_range)}°F\n')

    plt.show()

#----------Main Program-----------

def main():
    avg_high_temps_bar_graph()
    highs_lows_temp()
    avg_snowfall_bar_graph()
    largest_temp_range_graph()


if __name__ == '__main__':
    main()

