import re

context = None

print("Bot: Welcome to CodePro!")
print("Bot: I can help you with our services, products, careers, and company information.")
print("Bot: Type 'bye' anytime to exit.\n")

while True:
    user = input("You: ").strip().lower()

    if re.search(r"\b(hi|hello|hey)\b", user):
        print("Bot: Hello! Welcome to CodePro. How can I assist you today?")

    elif re.search(r"\b(company|about|who are you|tell me about company)\b", user):
        print(
            "Bot: CodePro is an AI and software development company based in Hyderabad, Pakistan. "
            "We specialize in AI agents, workflow automation, custom software development, web applications, "
            "and business automation solutions."
        )
        context = "about company"

    elif re.search(r"\b(service|services)\b", user):
        print(
            "Bot: We offer Web Development, Workflow Automation, AI Agents, "
            "Software Development, and Business Management Solutions."
        )
        context = "services"

    elif re.search(r"\b(price|pricing|cost)\b", user):
        print(
            "Bot: Our pricing depends on your project requirements. "
            "Feel free to share your needs for a customized quote."
        )
        context = "pricing"

    elif re.search(r"\b(contact|phone)\b", user):
        print("Bot: You can reach us at +92-333-0288555.")

    elif re.search(r"\b(email)\b", user):
        print("Bot: You can email us at careers@codepro.com.pk.")

    elif re.search(r"\b(time|timing|hours)\b", user):
        print("Bot: Our office hours are Monday to Friday, 9:00 AM to 6:00 PM.")

    elif re.search(r"\b(location|address)\b", user):
        print(
            "Bot: Our office is located at A24, Behind Data Medical Center, "
            "Wadhu Wah Road, Qasimabad, Hyderabad."
        )

    elif re.search(r"\b(support|help)\b", user):
        print(
            "Bot: Our support team is available during office hours and will be happy to assist you."
        )

    elif re.search(r"\b(job|career|vacancy)\b", user):
        print(
            "Bot: Visit https://codepro.com.pk to explore job and career opportunities at CodePro."
        )

    elif re.search(r"\b(internship|intern)\b", user):
        print(
            "Bot: We offer internship opportunities in Python Programming, "
            "Web Development, and Digital Marketing."
        )
        context = "internship"

    elif re.search(r"\b(website|site)\b", user):
        print("Bot: Visit our website at https://codepro.com.pk")

    elif re.search(r"\b(product|products|solutions|offering)\b", user):
        print(
            "Bot: CodePro offers AI agents, workflow automation solutions, "
            "custom software applications, and web development services tailored to business needs."
        )
        context = "products"

    elif re.search(r"\b(technology|technologies|tech stack|tools)\b", user):
        print(
            "Bot: We work with modern technologies including Python, AI tools, "
            "workflow automation platforms, and web development technologies."
        )
        context = "technologies"

    elif re.search(r"\b(thanks|thank you)\b", user):
        print("Bot: You're welcome! I'm happy to help.")

    elif re.search(r"\b(more|details|tell me more)\b", user):

        if context == "services":
            print(
                "Bot: We develop custom websites, intelligent AI solutions, "
                "and scalable software tailored to business needs."
            )

        elif context == "pricing":
            print(
                "Bot: We provide customized pricing packages based on project scope, "
                "features, and business requirements."
            )

        elif context == "internship":
            print(
                "Bot: Our internships include hands-on projects, mentorship, "
                "and practical learning opportunities."
            )

        elif context == "about company":
            print(
                "Bot: Our mission is to help businesses improve productivity and "
                "grow through intelligent automation and modern software solutions."
            )

        elif context == "products":
            print(
                "Bot: Our products and solutions are designed to automate business "
                "processes, improve efficiency, and support digital transformation."
            )

        elif context == "technologies":
            print(
                "Bot: We use modern development practices and technologies to build "
                "secure, scalable, and efficient software solutions."
            )

        else:
            print(
                "Bot: Could you please tell me which topic you'd like to know more about?"
            )

    elif re.search(r"\b(bye|exit|quit)\b", user):
        print("Bot: Thank you for visiting CodePro. Have a great day! 👋")
        break

    else:
        print(
            "Bot: I'm sorry, I didn't quite understand that. "
            "Could you please rephrase your question?"
        )