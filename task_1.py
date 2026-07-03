book_profile = {
"title": "Основи програмування", "author": "Іван Петренко", "year": 2023, "pages_count" : 555, "book_cover" : "тверда",
"publisher_info": {
"name": "Наукова думка",
"city": "Київ" }
}
#1
title_and_author = book_profile["title"] + ", " + book_profile["author"]
print(title_and_author)
publisher = book_profile["publisher_info"]["name"]
print(f"Назва видавництва: '{publisher}'")
print(f"Книга '{book_profile["title"]}' автора {book_profile["author"].replace("Іван Петренко", "Івана Петренка")} була видана у місті {book_profile["publisher_info"]["city"].replace("Київ", "Києві")}.")
year = book_profile.get("year", "Рік видання невідомий")
print(f"Рік видання: {year}")
print ('hjdbsjfndjknvsdmcklsd')
