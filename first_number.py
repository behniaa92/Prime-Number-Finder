import tkinter as tk
from random import choices

app = tk.Tk()
app.title("Prime Number Finder")
app.geometry("800x650")
app.configure(background="#11111f")

def app_section_main(event):

    def first_app(event):

        def reset_error(event):

            first_text.destroy()
            second_text.destroy()
            first_button.destroy()

            app_section_main(None)

        def first_app_formula(event):

            def reset_the_first_app(event):

                third_text.destroy()
                second_button.destroy()

                first_app(None)

            try:

                if float(second_text.get()) == int(second_text.get()):

                    if int(second_text.get()) > 1:

                        x = 0
                        for i in range(2, int(second_text.get())):

                            if int(second_text.get())/i == int(int(second_text.get())/i):

                                x = 1
                                break

                        if x == 0:

                            first_text.destroy()
                            second_text.destroy()
                            first_button.destroy()

                            third_text = tk.Label(app, text="This is a prime number", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                            third_text.pack(pady=(270, 10))

                            second_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                            second_button.pack()
                            second_button.bind("<Button-1>", reset_the_first_app)

                        else:

                            first_text.destroy()
                            second_text.destroy()
                            first_button.destroy()

                            third_text = tk.Label(app, text="This is a composite number", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                            third_text.pack(pady=(270, 10))

                            second_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                            second_button.pack()
                            second_button.bind("<Button-1>", reset_the_first_app)

                    elif int(second_text.get()) < 1:

                        first_text.destroy()
                        second_text.destroy()
                        first_button.destroy()

                        third_text = tk.Label(app, text="This number cannot be classified", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                        third_text.pack(pady=(270, 10))

                        second_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                        second_button.pack()
                        second_button.bind("<Button-1>", reset_the_first_app)

                    else:

                        first_text.destroy()
                        second_text.destroy()
                        first_button.destroy()

                        third_text = tk.Label(app, text="This number is neither prime nor composite", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                        third_text.pack(pady=(270, 10))

                        second_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                        second_button.pack()
                        second_button.bind("<Button-1>", reset_the_first_app)

            except Exception:

                first_text.destroy()
                second_text.destroy()
                first_button.destroy()

                third_text = tk.Label(app, text="Invalid input", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                third_text.pack(pady=(270, 10))

                second_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                second_button.pack()
                second_button.bind("<Button-1>", reset_the_first_app)

        text1_for_app.destroy()
        text2_for_app.destroy()

        first_text = tk.Label(app, text="Enter a number", bg="#e5e1ff", fg="#151188", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
        first_text.pack(pady=(270,10))

        second_text = tk.Entry(app, bd=3, fg="#333333", bg="#aaaaaa", font=("Times New Roman", 40, "italic"))
        second_text.pack()
        second_text.bind("<Return>", first_app_formula)

        first_button = tk.Label(app, text="Exit", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
        first_button.pack()
        first_button.bind("<Button-1>", reset_error)

    def second_app(event):

        def exit_the_second_app(event):

            first_text.destroy()
            second_text.destroy()
            first_button.destroy()

            app_section_main(None)

        def second_app_formula(event):

            def reset_the_second_app(event):

                third_text.destroy()
                fourth_text.destroy()
                fifth_text.destroy()
                sixth_text.destroy()
                seventh_text.destroy()
                second_button.destroy()

                second_app(None)

            def reset_error(event):

                third_text.destroy()
                second_button.destroy()

                second_app(None)

            try:

                if float(second_text.get()) == int(second_text.get()):

                    if int(second_text.get()) > 1:

                        x = []
                        n = []
                        a = []
                        b = ''
                        c = ''
                        d = ''

                        for i in range(1, int(second_text.get())+1):

                            z = 0
                            if i != 1:

                                for y in range(2, i):

                                    if i / y == int(i / y):
                                        z = 1

                                if z == 0 and i**2 <= int(second_text.get()):
                                    x.append(i)

                            if int(second_text.get()) / i == int(int(second_text.get()) / i):
                                n.append(i)

                        for i in range(len(x)):

                            for y in range(len(n)):

                                if x[i] == n[y]:
                                    a.append(x[i])

                        for i in range(len(x)):

                            b += str(x[i])
                            if i != len(x)-1:
                                b += ' , '

                        if b == '':
                            b = '__'

                        for y in range(len(n)):

                            c += str(n[y])
                            if y != len(n)-1:
                                c += ' , '

                        for i in range(len(a)):

                            d += str(a[i])
                            if i != len(a) - 1:
                                d += ' , '

                        if d == '':
                            d = '__'

                        third_text = tk.Label(app, text=f'Prime numbers whose squares are not greater than {second_text.get()}: {b}', bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        third_text.pack(pady=10, anchor="w")

                        fourth_text = tk.Label(app, text=f'Divisors of {second_text.get()}: {c}', bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        fourth_text.pack(pady=10, anchor="w")

                        fifth_text = tk.Label(app, text=f'Common values among the prime numbers whose squares are not greater than {second_text.get()} and the divisors of {second_text.get()}: {d}', bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        fifth_text.pack(pady=10, anchor="w")

                        sixth_text = tk.Label(app,text=f'Number of divisors of {second_text.get()}: {len(n)}', bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        sixth_text.pack(pady=10, anchor="w")

                        if len(n) == 2:

                            seventh_text = tk.Label(app, text="This is a prime number", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                            seventh_text.pack(pady=(120, 10))

                        else:

                            seventh_text = tk.Label(app, text="This is a composite number", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                            seventh_text.pack(pady=(120, 10))

                        second_button = tk.Label(app, text="Exit", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                        second_button.pack()
                        second_button.bind("<Button-1>", reset_the_second_app)

                        first_text.destroy()
                        second_text.destroy()
                        first_button.destroy()

                    elif int(second_text.get()) < 1:

                        first_text.destroy()
                        second_text.destroy()
                        first_button.destroy()

                        third_text = tk.Label(app, text="This number cannot be classified", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                        third_text.pack(pady=(270, 10))

                        second_button = tk.Label(app, text="Exit", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                        second_button.pack()
                        second_button.bind("<Button-1>", reset_error)

                    else:

                        first_text.destroy()
                        second_text.destroy()
                        first_button.destroy()

                        third_text = tk.Label(app, text="Prime numbers whose squares are not greater than 1: —", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        third_text.pack(pady=10, anchor="w")

                        fourth_text = tk.Label(app, text="Divisors of 1: 1", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        fourth_text.pack(pady=10, anchor="w")

                        fifth_text = tk.Label(app, text="Common values between prime numbers whose squares are not greater than 1 and the divisors of 1: —", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        fifth_text.pack(pady=10, anchor="w")

                        sixth_text = tk.Label(app, text="Number of divisors of 1: 1", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 18, "italic"))
                        sixth_text.pack(pady=10, anchor="w")

                        seventh_text = tk.Label(app, text="This number is neither prime nor composite", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                        seventh_text.pack(pady=(120, 10))

                        second_button = tk.Label(app, text="Exit", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                        second_button.pack()
                        second_button.bind("<Button-1>", reset_the_second_app)

            except Exception:

                first_text.destroy()
                second_text.destroy()
                first_button.destroy()

                third_text = tk.Label(app, text="Invalid input", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
                third_text.pack(pady=(270, 10))

                second_button = tk.Label(app, text="Exit", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
                second_button.pack()
                second_button.bind("<Button-1>", reset_error)

        text1_for_app.destroy()
        text2_for_app.destroy()

        first_text = tk.Label(app, text="Enter a number", bg="#ffe1e5", fg="#881115", bd=5, relief="sunken", font=("Times New Roman", 40, "italic"))
        first_text.pack(pady=(270, 10))

        second_text = tk.Entry(app, bd=3, fg="#333333", bg="#aaaaaa", font=("Times New Roman", 40, "italic"))
        second_text.pack()
        second_text.bind("<Return>", second_app_formula)

        first_button = tk.Label(app, text="Exit", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
        first_button.pack()
        first_button.bind("<Button-1>", exit_the_second_app)

    text1_for_app = tk.Label(app, text="Quick Answer", bg="#e5e1ff", fg="#151188", bd=5, relief="raised", font=("Times New Roman", 40, ("italic")))
    text1_for_app.pack(pady=(250, 30))
    text1_for_app.bind("<Button-1>", first_app)

    text2_for_app = tk.Label(app, text="Mathematical Explanation", bg="#ffe1e5", fg="#881115", bd=5, relief="raised", font=("Times New Roman", 40, "italic"))
    text2_for_app.pack()
    text2_for_app.bind("<Button-1>", second_app)

def animation_app(event):

    animation = tk.Canvas(app, bg="#11111f", highlightbackground="#11111f")
    animation.pack()
    animation.place(x=-10, y=550, width=1000, height=300)

    first_shape_mobile = animation.create_rectangle(100, 55, 150, 105, fill="blue", outline="#0000cf")
    second_shape_mobile = animation.create_rectangle(600, 155, 650, 205, fill="red", outline="#cf0000")

    animation.create_oval(50, 5, 100, 55, fill="gray", outline="#505050")
    animation.create_oval(150, 5, 200, 55, fill="gray", outline="#606060")
    animation.create_oval(250, 5, 300, 55, fill="gray", outline="#606060")
    animation.create_oval(350, 5, 400, 55, fill="gray", outline="#606060")
    animation.create_oval(450, 5, 500, 55, fill="gray", outline="#606060")
    animation.create_oval(550, 5, 600, 55, fill="gray", outline="#606060")
    animation.create_oval(650, 5, 700, 55, fill="gray", outline="#606060")
    animation.create_oval(50, 105, 100, 155, fill="gray", outline="#606060")
    animation.create_oval(150, 105, 200, 155, fill="gray", outline="#606060")
    animation.create_oval(250, 105, 300, 155, fill="gray", outline="#606060")
    animation.create_oval(350, 105, 400, 155, fill="gray", outline="#606060")
    animation.create_oval(450, 105, 500, 155, fill="gray", outline="#606060")
    animation.create_oval(550, 105, 600, 155, fill="gray", outline="#606060")
    animation.create_oval(650, 105, 700, 155, fill="gray", outline="#606060")
    animation.create_oval(50, 205, 100, 255, fill="gray", outline="#606060")
    animation.create_oval(150, 205, 200, 255, fill="gray", outline="#606060")
    animation.create_oval(250, 205, 300, 255, fill="gray", outline="#606060")
    animation.create_oval(350, 205, 400, 255, fill="gray", outline="#606060")
    animation.create_oval(450, 205, 500, 255, fill="gray", outline="#606060")
    animation.create_oval(550, 205, 600, 255, fill="gray", outline="#606060")
    animation.create_oval(650, 205, 700, 255, fill="gray", outline="#606060")

    first_text_mobile = animation.create_text( 125, 82, text="E⁻", fill="white", font=("Times New Roman", 20, "italic"))
    second_text_mobile = animation.create_text(625, 182, text="E⁺", fill="white", font=("Times New Roman", 20, "italic"))

    animation.create_text(75, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(175, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(275, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(375, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(475, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(575, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(675, 27, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(75, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(175, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(275, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(375, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(475, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(575, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(675, 127, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(75, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(175, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(275, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(375, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(475, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(575, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(675, 227, text="FC", fill="white", font=("Times New Roman", 20, "italic"))
    animation.create_text(370, 127, text="U → F → ...\n... → K → t", fill="white", font=("Times New Roman", 90, ("italic", "bold")))

    def thirty_second_move():

        if animation.coords(first_shape_mobile) != [500, 155, 550, 205] or animation.coords(second_shape_mobile) != [200, 55, 250, 105]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, thirty_second_move)

        else:

            animation.coords(first_shape_mobile, 500, 155, 550, 205)
            animation.coords(second_shape_mobile, 200, 55, 250, 105)
            animation.coords(first_text_mobile, 525, 182)
            animation.coords(second_text_mobile, 225, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 8, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()
            elif x == 4:
                thirty_first_move()

            elif x == 5:
                twenty_first_move()

            elif x == 6:
                twenty_second_move()

    def thirty_first_move():

        if animation.coords(first_shape_mobile) != [400, 155, 450, 205] or animation.coords(second_shape_mobile) != [300, 55, 350, 105]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, thirty_first_move)

        else:

            animation.coords(first_shape_mobile, 400, 155, 450, 205)
            animation.coords(second_shape_mobile, 300, 55, 350, 105)
            animation.coords(first_text_mobile, 425, 182)
            animation.coords(second_text_mobile, 325, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 8, 1, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                nineteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def thirtieth_move():

        if animation.coords(first_shape_mobile) != [500, 55, 550, 105] or animation.coords(second_shape_mobile) != [200, 155, 250, 205]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, thirtieth_move)

        else:

            animation.coords(first_shape_mobile, 500, 55, 550, 105)
            animation.coords(second_shape_mobile, 200, 155, 250, 205)
            animation.coords(first_text_mobile, 525, 82)
            animation.coords(second_text_mobile, 225, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 8, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                twentieth_ninth_move()

            elif x == 5:
                twelfth_move()

            elif x == 6:
                first_move()

    def twentieth_ninth_move():

        if animation.coords(first_shape_mobile) != [400, 55, 450, 105] or animation.coords(second_shape_mobile) != [300, 155, 350, 205]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, twentieth_ninth_move)

        else:

            animation.coords(first_shape_mobile, 400, 55, 450, 105)
            animation.coords(second_shape_mobile, 300, 155, 350, 205)
            animation.coords(first_text_mobile, 425, 82)
            animation.coords(second_text_mobile, 325, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 8, 1, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                tenth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def twenty_eighth_move():

        if animation.coords(first_shape_mobile) != [300, 155, 350, 205] or animation.coords(second_shape_mobile) != [400, 55, 450, 105]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, twenty_eighth_move)

        else:

            animation.coords(first_shape_mobile, 300, 155, 350, 205)
            animation.coords(second_shape_mobile, 400, 55, 450, 105)
            animation.coords(first_text_mobile, 325, 182)
            animation.coords(second_text_mobile, 425, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 8, 1, 1, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                seventeenth_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def twenty_seventh_move():

        if animation.coords(first_shape_mobile) != [300, 55, 350, 105] or animation.coords(second_shape_mobile) != [400, 155, 450, 205]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, twenty_seventh_move)

        else:

            animation.coords(first_shape_mobile, 300, 55, 350, 105)
            animation.coords(second_shape_mobile, 400, 155, 450, 205)
            animation.coords(first_text_mobile, 325, 82)
            animation.coords(second_text_mobile, 425, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[8, 1, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                eighth_move()

            elif x == 2:
                fifteen_move()

            elif x == 3:
                twenty_fifth_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def twenty_sixth_move():

        if animation.coords(first_shape_mobile) != [200, 155, 250, 205] or animation.coords(second_shape_mobile) != [500, 55, 550, 105]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, twenty_sixth_move)

        else:

            animation.coords(first_shape_mobile, 200, 155, 250, 205)
            animation.coords(second_shape_mobile, 500, 55, 550, 105)
            animation.coords(first_text_mobile, 225, 182)
            animation.coords(second_text_mobile, 525, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[8, 1, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                fourteenth_move()

            elif x == 2:
                third_move()

            elif x == 3:
                sixteen_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def twenty_fifth_move():

        if animation.coords(first_shape_mobile) != [200, 55, 250, 105] or animation.coords(second_shape_mobile) != [500, 155, 550, 205]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, twenty_fifth_move)

        else:

            animation.coords(first_shape_mobile, 200, 55, 250, 105)
            animation.coords(second_shape_mobile, 500, 155, 550, 205)
            animation.coords(first_text_mobile, 225, 82)
            animation.coords(second_text_mobile, 525, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 8, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                sixth_move()

            elif x == 3:
                seventh_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def twenty_fourth_move():

        if animation.coords(first_shape_mobile) != [100, 155, 150, 205] or animation.coords(second_shape_mobile) != [600, 55, 650, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, twenty_fourth_move)

        else:

            animation.coords(first_shape_mobile, 100, 155, 150, 205)
            animation.coords(second_shape_mobile, 600, 55, 650, 105)
            animation.coords(first_text_mobile, 125, 182)
            animation.coords(second_text_mobile, 625, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 4, 1.5], k=1)[0]

            if x == 1:
                thirteenth_move()

            elif x == 2:
                sixteen_move()

            elif x == 3:
                eighteenth_move()

            elif x == 4:
                twentieth_move()

            elif x == 5:
                twenty_second_move()

            elif x == 6:
                fourth_move()

    def twenty_third_move():

        if animation.coords(first_shape_mobile) != [600, 55, 650, 105] or animation.coords(second_shape_mobile) != [100, 155, 150, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, twenty_third_move)

        else:

            animation.coords(first_shape_mobile, 600, 55, 650, 105)
            animation.coords(second_shape_mobile, 100, 155, 150, 205)
            animation.coords(first_text_mobile, 625, 82)
            animation.coords(second_text_mobile, 125, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 4, 1.5], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                twentieth_ninth_move()

            elif x == 5:
                thirtieth_move()

            elif x == 6:
                second_move()

    def twenty_second_move():

        if animation.coords(first_shape_mobile) != [600, 155, 650, 205] or animation.coords(second_shape_mobile) != [100, 55, 150, 105]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, twenty_second_move)

        else:

            animation.coords(first_shape_mobile, 600, 155, 650, 205)
            animation.coords(second_shape_mobile, 100, 55, 150, 105)
            animation.coords(first_text_mobile, 625, 182)
            animation.coords(second_text_mobile, 125, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 8], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                thirty_first_move()

            elif x == 5:
                thirty_second_move()

            elif x == 6:
                twenty_third_move()

    def twenty_first_move():

        if animation.coords(first_shape_mobile) != [500, 55, 550, 105] or animation.coords(second_shape_mobile) != [200, 155, 250, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, twenty_first_move)
        else:

            animation.coords(first_shape_mobile, 500, 55, 550, 105)
            animation.coords(second_shape_mobile, 200, 155, 250, 205)
            animation.coords(first_text_mobile, 525, 82)
            animation.coords(second_text_mobile, 225, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 1.5, 4], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                twentieth_ninth_move()

            elif x == 5:
                twelfth_move()

            elif x == 6:
                first_move()

    def twentieth_move():

        if animation.coords(first_shape_mobile) != [500, 155, 550, 205] or animation.coords(second_shape_mobile) != [200, 55, 250, 105]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, twentieth_move)

        else:

            animation.coords(first_shape_mobile, 500, 155, 550, 205)
            animation.coords(second_shape_mobile, 200, 55, 250, 105)
            animation.coords(first_text_mobile, 525, 182)
            animation.coords(second_text_mobile, 225, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 8, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                thirty_first_move()

            elif x == 5:
                twenty_first_move()

            elif x == 6:
                twenty_second_move()

    def nineteenth_move():

        if animation.coords(first_shape_mobile) != [400, 55, 450, 105] or animation.coords(second_shape_mobile) != [300, 155, 350, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, nineteenth_move)

        else:

            animation.coords(first_shape_mobile, 400, 55, 450, 105)
            animation.coords(second_shape_mobile, 300, 155, 350, 205)
            animation.coords(first_text_mobile, 425, 82)
            animation.coords(second_text_mobile, 325, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 1.5, 4, 4], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                tenth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def eighteenth_move():

        if animation.coords(first_shape_mobile) != [400, 155, 450, 205] or animation.coords(second_shape_mobile) != [300, 55, 350, 105]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, eighteenth_move)

        else:

            animation.coords(first_shape_mobile, 400, 155, 450, 205)
            animation.coords(second_shape_mobile, 300, 55, 350, 105)
            animation.coords(first_text_mobile, 425, 182)
            animation.coords(second_text_mobile, 325, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 8, 1, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                nineteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def seventeenth_move():

        if animation.coords(first_shape_mobile) != [300, 55, 350, 105] or animation.coords(second_shape_mobile) != [400, 155, 450, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, seventeenth_move)

        else:

            animation.coords(first_shape_mobile, 300, 55, 350, 105)
            animation.coords(second_shape_mobile, 400, 155, 450, 205)
            animation.coords(first_text_mobile, 325, 82)
            animation.coords(second_text_mobile, 425, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1.5, 4, 4, 4, 4, 4], k=1)[0]

            if x == 1:
                eighth_move()

            elif x == 2:
                fifteen_move()

            elif x == 3:
                twenty_fifth_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def sixteen_move():

        if animation.coords(first_shape_mobile) != [300, 155, 350, 205] or animation.coords(second_shape_mobile) != [400, 55, 450, 105]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, sixteen_move)

        else:

            animation.coords(first_shape_mobile, 300, 155, 350, 205)
            animation.coords(second_shape_mobile, 400, 55, 450, 105)
            animation.coords(first_text_mobile, 325, 182)
            animation.coords(second_text_mobile, 425, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 8, 1, 1, 1], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                seventeenth_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def fifteen_move():

        if animation.coords(first_shape_mobile) != [100, 55, 150, 105] or animation.coords(second_shape_mobile) != [600, 155, 650, 205]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, fifteen_move)

        else:

            animation.coords(first_shape_mobile, 100, 55, 150, 105)
            animation.coords(second_shape_mobile, 600, 155, 650, 205)
            animation.coords(first_text_mobile, 125, 82)
            animation.coords(second_text_mobile, 625, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 8], k=1)[0]

            if x == 1:
                first_move()

            elif x == 2:
                fifth_move()

            elif x == 3:
                seventh_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                twenty_fourth_move()

    def fourteenth_move():

        if animation.coords(first_shape_mobile) != [200, 55, 250, 105] or animation.coords(second_shape_mobile) != [500, 155, 550, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, fourteenth_move)

        else:

            animation.coords(first_shape_mobile, 200, 55, 250, 105)
            animation.coords(second_shape_mobile, 500, 155, 550, 205)
            animation.coords(first_text_mobile, 225, 82)
            animation.coords(second_text_mobile, 525, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 1.5, 4, 4, 4, 4], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                sixth_move()

            elif x == 3:
                seventh_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def thirteenth_move():

        if animation.coords(first_shape_mobile) != [200, 155, 250, 205] or animation.coords(second_shape_mobile) != [500, 55, 550, 105]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, thirteenth_move)

        else:
            animation.coords(first_shape_mobile, 200, 155, 250, 205)
            animation.coords(second_shape_mobile, 500, 55, 550, 105)
            animation.coords(first_text_mobile, 225, 182)
            animation.coords(second_text_mobile, 525, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[8, 1, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                fourteenth_move()

            elif x == 2:
                third_move()

            elif x == 3:
                sixteen_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def twelfth_move():

        if animation.coords(first_shape_mobile) != [500, 155, 550, 205] or animation.coords(second_shape_mobile) != [200, 55, 250, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, twelfth_move)

        else:

            animation.coords(first_shape_mobile, 500, 155, 550, 205)
            animation.coords(second_shape_mobile, 200, 55, 250, 105)
            animation.coords(first_text_mobile, 525, 182)
            animation.coords(second_text_mobile, 225, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 1.5, 4], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                thirty_first_move()

            elif x == 5:
                twenty_first_move()

            elif x == 6:
                twenty_second_move()

    def eleventh_move():

        if animation.coords(first_shape_mobile) != [500, 55, 550, 105] or animation.coords(second_shape_mobile) != [200, 155, 250, 205]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, eleventh_move)

        else:

            animation.coords(first_shape_mobile, 500, 55, 550, 105)
            animation.coords(second_shape_mobile, 200, 155, 250, 205)
            animation.coords(first_text_mobile, 525, 82)
            animation.coords(second_text_mobile, 225, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 8, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                twentieth_ninth_move()
            elif x == 5:
                twelfth_move()

            elif x == 6:
                first_move()

    def tenth_move():

        if animation.coords(first_shape_mobile) != [400, 155, 450, 205] or animation.coords(second_shape_mobile) != [300, 55, 350, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, tenth_move)

        else:

            animation.coords(first_shape_mobile, 400, 155, 450, 205)
            animation.coords(second_shape_mobile, 300, 55, 350, 105)
            animation.coords(first_text_mobile, 425, 182)
            animation.coords(second_text_mobile, 325, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 1.5, 4, 4], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                nineteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def ninth_move():

        if animation.coords(first_shape_mobile) != [400, 55, 450, 105] or animation.coords(second_shape_mobile) != [300, 155, 350, 205]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, ninth_move)

        else:

            animation.coords(first_shape_mobile, 400, 55, 450, 105)
            animation.coords(second_shape_mobile, 300, 155, 350, 205)
            animation.coords(first_text_mobile, 425, 82)
            animation.coords(second_text_mobile, 325, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 8, 1, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                tenth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def eighth_move():

        if animation.coords(first_shape_mobile) != [300, 155, 350, 205] or animation.coords(second_shape_mobile) != [400, 55, 450, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, eighth_move)

        else:

            animation.coords(first_shape_mobile, 300, 155, 350, 205)
            animation.coords(second_shape_mobile, 400, 55, 450, 105)
            animation.coords(first_text_mobile, 325, 182)
            animation.coords(second_text_mobile, 425, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 1.5, 4, 4, 4], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                seventeenth_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def seventh_move():

        if animation.coords(first_shape_mobile) != [300, 55, 350, 105] or animation.coords(second_shape_mobile) != [400, 155, 450, 205]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, seventh_move)

        else:

            animation.coords(first_shape_mobile, 300, 55, 350, 105)
            animation.coords(second_shape_mobile, 400, 155, 450, 205)
            animation.coords(first_text_mobile, 325, 82)
            animation.coords(second_text_mobile, 425, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[8, 1, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                eighth_move()

            elif x == 2:
                fifteen_move()

            elif x == 3:
                twenty_fifth_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def sixth_move():

        if animation.coords(first_shape_mobile) != [200, 155, 250, 205] or animation.coords(second_shape_mobile) != [500, 55, 550, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, sixth_move)

        else:

            animation.coords(first_shape_mobile, 200, 155, 250, 205)
            animation.coords(second_shape_mobile, 500, 55, 550, 105)
            animation.coords(first_text_mobile, 225, 182)
            animation.coords(second_text_mobile, 525, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1.5, 4, 4, 4, 4, 4], k=1)[0]

            if x == 1:
                fourteenth_move()

            elif x == 2:
                third_move()

            elif x == 3:
                sixteen_move()

            elif x == 4:
                eighteenth_move()

            elif x == 5:
                twentieth_move()

            elif x == 6:
                twenty_second_move()

    def fifth_move():

        if animation.coords(first_shape_mobile) != [200, 55, 250, 105] or animation.coords(second_shape_mobile) != [500, 155, 550, 205]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, fifth_move)

        else:

            animation.coords(first_shape_mobile, 200, 55, 250, 105)
            animation.coords(second_shape_mobile, 500, 155, 550, 205)
            animation.coords(first_text_mobile, 225, 82)
            animation.coords(second_text_mobile, 525, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 8, 1, 1, 1, 1], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                sixth_move()

            elif x == 3:
                seventh_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                first_move()

    def fourth_move():

        if animation.coords(first_shape_mobile) != [100, 55, 150, 105] or animation.coords(second_shape_mobile) != [600, 155, 650, 205]:

            animation.move(first_shape_mobile, 0, -1)
            animation.move(second_shape_mobile, 0, 1)
            animation.move(first_text_mobile, 0, -1)
            animation.move(second_text_mobile, 0, 1)

            app.after(4, fourth_move)

        else:

            animation.coords(first_shape_mobile, 100, 55, 150, 105)
            animation.coords(second_shape_mobile, 600, 155, 650, 205)
            animation.coords(first_text_mobile, 125, 82)
            animation.coords(second_text_mobile, 625, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 4, 1.5], k=1)[0]

            if x == 1:
                first_move()

            elif x == 2:
                fifth_move()

            elif x == 3:
                seventh_move()

            elif x == 4:
                ninth_move()

            elif x == 5:
                eleventh_move()

            elif x == 6:
                twenty_fourth_move()

    def third_move():

        if animation.coords(first_shape_mobile) != [100, 155, 150, 205] or animation.coords(second_shape_mobile) != [600, 55, 650, 105]:

            animation.move(first_shape_mobile, -1, 0)
            animation.move(second_shape_mobile, 1, 0)
            animation.move(first_text_mobile, -1, 0)
            animation.move(second_text_mobile, 1, 0)

            app.after(4, third_move)

        else:

            animation.coords(first_shape_mobile, 100, 155, 150, 205)
            animation.coords(second_shape_mobile, 600, 55, 650, 105)
            animation.coords(first_text_mobile, 125, 182)
            animation.coords(second_text_mobile, 625, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 8], k=1)[0]

            if x == 1:
                thirteenth_move()

            elif x == 2:
                sixteen_move()

            elif x == 3:
                eighteenth_move()

            elif x == 4:
                twentieth_move()

            elif x == 5:
                twenty_second_move()

            elif x == 6:
                fourth_move()

    def second_move():

        if animation.coords(first_shape_mobile) != [600, 155, 650, 205] or animation.coords(second_shape_mobile) != [100, 55, 150, 105]:

            animation.move(first_shape_mobile, 0, 1)
            animation.move(second_shape_mobile, 0, -1)
            animation.move(first_text_mobile, 0, 1)
            animation.move(second_text_mobile, 0, -1)

            app.after(4, second_move)

        else:

            animation.coords(first_shape_mobile, 600, 155, 650, 205)
            animation.coords(second_shape_mobile, 100, 55, 150, 105)
            animation.coords(first_text_mobile, 625, 182)
            animation.coords(second_text_mobile, 125, 82)

            x = choices([1, 2, 3, 4, 5, 6], weights=[4, 4, 4, 4, 4, 1.5], k=1)[0]

            if x == 1:
                third_move()

            elif x == 2:
                twenty_sixth_move()

            elif x == 3:
                twenty_eighth_move()

            elif x == 4:
                thirty_first_move()

            elif x == 5:
                thirty_second_move()

            elif x == 6:
                twenty_third_move()

    def first_move():

        if animation.coords(first_shape_mobile) != [600, 55, 650, 105] and animation.coords(second_shape_mobile) != [100, 155, 150, 205]:

            animation.move(first_shape_mobile, 1, 0)
            animation.move(second_shape_mobile, -1, 0)
            animation.move(first_text_mobile, 1, 0)
            animation.move(second_text_mobile, -1, 0)

            app.after(4, first_move)

        else:

            animation.coords(first_shape_mobile, 600, 55, 650, 105)
            animation.coords(second_shape_mobile, 100, 155, 150, 205)
            animation.coords(first_text_mobile, 625, 82)
            animation.coords(second_text_mobile, 125, 182)

            x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 8], k=1)[0]

            if x == 1:
                fifteen_move()

            elif x == 2:
                twenty_fifth_move()

            elif x == 3:
                twenty_seventh_move()

            elif x == 4:
                twentieth_ninth_move()

            elif x == 5:
                thirtieth_move()

            elif x == 6:
                second_move()

    x = choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 1], k=1)[0]

    if x == 1:
        first_move()

    elif x == 2:
        fifth_move()

    elif x == 3:
        seventh_move()

    elif x == 4:
        ninth_move()

    elif x == 5:
        eleventh_move()

    elif x == 6:
        twenty_fourth_move()

app_section_main(None)
app.after(0, animation_app(None))
app.mainloop()