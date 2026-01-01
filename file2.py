def count_file_contents(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            num_character = len(content)
            num_words = len(content.split())
            num_lines = content.count('\n') + 1 if content else 0
        print(f"characters:{num_character}")
        print(f"words:{num_words}")
        print(f"lines:{num_lines}")
    except Exception as e:
        print(f"an error is occcured:{e}")
        file_path = 'example.txt'
    count_file_contents(file_path)  