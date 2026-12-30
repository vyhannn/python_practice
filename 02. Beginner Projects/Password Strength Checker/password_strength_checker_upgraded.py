import customtkinter as ctk

ctk.set_appearance_mode("light")

app = ctk.CTk()

app.title("Password Strength Checker")
app.geometry("550x500")


title_label = ctk.CTkLabel(
    app,
    text="Password Strength Checker",
    font=("Arial", 26, "bold"),
    text_color="black"
)

title_label.pack(pady=20)


password_var = ctk.StringVar()


password_entry = ctk.CTkEntry(
    app,
    textvariable=password_var,
    placeholder_text="Enter your password",
    width=450,
    height=45,
    font=("Arial", 16),
    corner_radius=8
)

password_entry.pack(pady=10)


error_label = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 14),
    text_color="red"
)

error_label.pack()


def check_password(*args):
    user_password = password_entry.get()
    print(user_password)

    has_uppercase = False
    has_lowercase = False
    has_digit = False
    has_space = False
    has_special_character = False

    length = len(user_password)
    score = 0

    for char in user_password:
        if char.isspace():
            has_space = True
            break

        if char.isupper():
            has_uppercase = True

        if char.islower():
            has_lowercase = True

        if char.isdigit():
            has_digit = True

        if not char.isalnum() and not char.isspace():
            has_special_character = True

    if has_space:
        error_label.configure(
            text="Password cannot contain spaces!"
        )
        return
    else:
        error_label.configure(text="")

    if length >= 8:
        length_label.configure(
            text="✔ At least 8 characters",
            text_color="green"
        )
        score += 1
    else:
        length_label.configure(
            text="✘ At least 8 characters",
            text_color="red"
        )
    
    if has_uppercase:
        uppercase_label.configure(
            text="✔ Contains uppercase letters",
            text_color="green"
        )
        score += 1
    else:
        uppercase_label.configure(
            text="✘ Contains uppercase letters",
            text_color="red"
        )

    if has_lowercase:
        lowercase_label.configure(
            text="✔ Contains lowercase letters",
            text_color="green"
        )
        score += 1
    else:
        lowercase_label.configure(
            text="✘ Contains lowercase letters",
            text_color="red"
        )

    if has_digit:
        digit_label.configure(
            text="✔ Contains numbers",
            text_color="green"
        )
        score += 1
    else:
        digit_label.configure(
            text="✘ Contains numbers",
            text_color="red"
        )
        
    if has_special_character:
        special_character_label.configure(
            text="✔ Contains special characters",
            text_color="green"
        )
        score += 1
    else:
        special_character_label.configure(
            text="✘ Contains special characters",
            text_color="red"
        )

    strength_bar.set(score / 5)

    if score <= 2:
        strength_bar.configure(progress_color="red")
    elif score <= 4:
        strength_bar.configure(progress_color="orange")
    else:
        strength_bar.configure(progress_color="green")


uppercase_label = ctk.CTkLabel(
    app,
    text="Contains uppercase letters",
    font=("Arial", 16),
    text_color="gray"
)

uppercase_label.pack(pady=5)


lowercase_label = ctk.CTkLabel(
    app,
    text="Contains lowercase letters",
    font=("Arial", 16),
    text_color="gray"
)

lowercase_label.pack(pady=5)


digit_label = ctk.CTkLabel(
    app,
    text="Contains a number",
    font=("Arial", 16),
    text_color="gray"
)

digit_label.pack(pady=5)


special_character_label = ctk.CTkLabel(
    app,
    text="Contains a special number",
    font=("Arial", 16),
    text_color="gray"
)

special_character_label.pack(pady=5)


length_label = ctk.CTkLabel(
    app,
    text="At least 8 characters",
    font=("Arial", 16),
    text_color="gray"
)

length_label.pack(pady=5)


strength_bar = ctk.CTkProgressBar(
    app,
    width=450,
    height=15,
    corner_radius=8,
    fg_color="lightgray",
    progress_color="green",
    orientation="horizontal",
    mode="determinate"
)

strength_bar.pack(pady=15)

strength_bar.set(0)


password_var.trace_add("write",check_password)


app.mainloop()

