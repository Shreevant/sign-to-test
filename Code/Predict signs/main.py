from tkinter import Tk, Label, TOP, X, SUNKEN, W, BOTTOM
from tkinter import ttk
from Prediction import pred_main


def main():
    window = Tk()
    window.title("Indian Sign Language Recognition")
    window.geometry("400x400+420+170")
    window.resizable(False, False)

    Label(
        window,
        text="User Panel",
        font=("arial", 20, "bold"),
        bg="grey16",
        fg="white",
        relief=SUNKEN,
    ).pack(side=TOP, fill=X)

    Label(
        window,
        text="Indian Sign Language Recognition System",
        font=("arial", 8, "bold"),
        bg="grey16",
        fg="white",
        relief=SUNKEN,
        anchor=W,
    ).pack(side=BOTTOM, fill=X)

    btn_predict = ttk.Button(window, text="Predict Sign", command=pred_main)
    btn_predict.place(x=125, y=160, width=150, height=35)

    def quit_app():
        window.destroy()

    btn_exit = ttk.Button(window, text="Exit", command=quit_app)
    btn_exit.place(x=125, y=230, width=150, height=35)

    window.mainloop()


if __name__ == "__main__":
    main()
