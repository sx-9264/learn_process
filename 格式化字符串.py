#format函数的运用
year = "马"
name = "laura"

message_content = """
律回春渐，新元肇启。
新岁甫至，福气东来。
金{0}贺岁，欢乐祥瑞。
金{0}敲门，五福临门。
给{1}及家人们拜年啦！
新春快乐，{0}年大吉！
""".format( year,name)
print(message_content)