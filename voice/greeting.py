from datetime import datetime


def get_greeting():

    current_hour = datetime.now().hour

    if 0 <= current_hour < 6:
        return "Good morning Boss! Starting too early today. How can I assist you?"

    elif 6 <= current_hour < 12:
        return "Good morning Boss!, How can I assist you today?"

    elif 12 <= current_hour < 16:
        return "Good afternoon Boss!, How can I assist you?"

    else:
        return "Welcome Back Boss!, What is Your Agenda?"
