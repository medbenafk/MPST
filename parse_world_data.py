rows = []
headers = []
with open("world_data.html", "r") as f:
    lines = f.readlines()
    last_line = 0
    for i in range(len(lines)):
        if "<tr" in lines[i]:
            while True:
                if "</tr>" in lines[i]:
                    break
                if "<th" in lines[i]:
                    begin = lines[i].index('>')+1
                    end = lines[i].index('</') if '</' in lines[i] else lines[i].index('<span')
                    header = lines[i][begin:end-1]
                    headers.append(header)
                i += 1
            last_line = i
            break
    lines = lines[last_line:]
    for i in range(len(lines)):
        if "<tr" in lines[i]:
            i += 1
            new_row = {}
            for header in headers:
                value = lines[i][lines[i].index('>')+1:lines[i].index('</')]
                new_row[header] = value
                i += 1
            rows.append(new_row)

with open("clean_world_data.txt", "w") as f:
    for header in headers:
        f.write(header + "\t")
    f.write("\n")
    for row in rows:
        for header in headers:
            f.write(row[header] + "\t")
        f.write("\n")