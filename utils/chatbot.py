import pandas as pd


class EduKitChatbot:

    def __init__(self, products_df):
        self.products = products_df

    def recommend_products(self, message):

        message = message.lower()

        recommendations = []

        keywords = {
            "science": [
                "science",
                "experiment",
                "chemistry",
                "physics",
                "lab"
            ],
            "math": [
                "math",
                "mathematics",
                "counting",
                "numbers",
                "abacus"
            ],
            "building": [
                "building",
                "blocks",
                "construction",
                "stem",
                "engineering"
            ],
            "coding": [
                "coding",
                "programming",
                "logic",
                "computer"
            ],
            "puzzle": [
                "puzzle",
                "brain",
                "logic",
                "thinking"
            ],
            "geography": [
                "map",
                "countries",
                "continents",
                "geography"
            ]
        }

        matched_category = None

        for category, words in keywords.items():
            if any(word in message for word in words):
                matched_category = category
                break

        if matched_category is None:
            return {
                "reply": "Please tell me what type of educational toy you are looking for.",
                "products": []
            }

        product_name_columns = [
            "Name",
            "Product Name",
            "name"
        ]

        description_columns = [
            "Description",
            "description",
            "Short Description"
        ]

        matched_products = []

        for _, row in self.products.iterrows():

            text = ""

            for col in product_name_columns:
                if col in self.products.columns:
                    text += str(row[col]) + " "

            for col in description_columns:
                if col in self.products.columns:
                    text += str(row[col]) + " "

            text = text.lower()

            if matched_category in text:
                matched_products.append(row.to_dict())

        if len(matched_products) == 0:

            return {
                "reply": f"I found no exact {matched_category} products. Please browse the catalog.",
                "products": []
            }

        return {
            "reply": f"I found {len(matched_products)} product(s) that may interest you.",
            "products": matched_products[:5]
        }


def get_chatbot_response(message, products_df):

    bot = EduKitChatbot(products_df)

    return bot.recommend_products(message)