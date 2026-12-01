print("您好，现在我们来做一个小测试，以便我们获取您的mbti。")

ei = input ("你觉得你是一个外向的人吗？（如果是请回答yes，以下问题同理）")
ns = input ("你觉得自己做事情靠直觉吗？")
ft = input ("你觉得自己是一个感性的人吗？")
jp = input ("你觉得自己是一个有计划的人吗？")

if ei == "yes" and ns == "yes" and ft =="yes" and jp == "yes" :
    print("您的mbti人格为ENFJ。")
    print("您是富有魅力和鼓舞人心的领导者，能够让听众着迷。")

if ei == "yes" and ns == "yes" and ft == "yes" and jp == "no" :
    print("您的mbti人格为ENFP。")
    print("您热情、富有创造力、善于交际，总能找到微笑的理由。")

if ei == "yes" and ns == "no" and ft == "yes" and jp == "yes" :
    print("您的mbti人格为ESFJ。")
    print("您非常有爱心、善于交际且受欢迎，总是乐于助人。")
    print("你和作者本人是相同的mbti诶，好巧。可以找作者本人领取小零食一份。")

if ei == "yes" and ns == "yes" and ft == "no" and jp == "yes" :
    print("您的mbti人格为ENTJ。")
    print("您是大胆、富有想象力、意志坚强的领导者，总能找到方法，或者创造方法。")

if ei == "yes" and ns == "yes" and ft == "no" and jp == "no" :
    print("您的mbti人格为ENTP。")
    print("您是聪明且好奇的思想家，无法抗拒智力挑战。")

if ei == "yes" and ns == "no" and ft == "no" and jp == "yes" :
    print("您的mbti人格为ESTJ。")
    print("您是优秀的管理者，在管理事务或人员方面无与伦比。")

if ei == "yes" and ns == "no" and ft == "no" and jp == "no" :
    print("您的mbti人格为ESTP。")
    print("您是聪明、精力充沛、洞察力敏锐的人，真正享受边缘生活。")

if ei == "yes" and ns == "no" and ft == "yes" and jp == "no" :
    print("您的mbti人格为ESFP。")
    print("您是自发的、精力充沛、热情的表演者，您身边的生活永远不会无聊。")

if ei == "no" and ns == "yes" and ft == "no" and jp == "yes" :
    print("您的mbti人格为INTJ。")
    print("您是富有想象力和战略思想的人，对一切都有计划。")

if ei == "no" and ns == "no" and ft == "no" and jp == "no" :
    print("您的mbti人格为INTP。")
    print("您是具有无限求知欲望的创新型发明家。")

if ei == "no" and ns == "yes" and ft == "yes" and jp == "yes" :
    print("您的mbti人格为INFJ。")
    print("您是安静而神秘，但却非常鼓舞人心且不知疲倦的理想主义者。")

if ei== "no" and ns == "yes" and ft == "yes" and jp == "no" :
    print("您的mbti人格为INFP。")
    print("您是富有诗意、善良和无私的人，总是热衷于帮助美好的事业。")

if ei == "no" and ns == "no" and ft == "no" and jp == "yes" :
    print("您的mbti人格为ISTJ。")
    print("您是务实且注重事实的个人，其可靠性不容置疑。")

if ei == "no" and ns == "no" and ft == "yes" and jp == "yes" :
    print("您的mbti人格为ISFJ。")
    print("您是非常专注和温暖的保护者，时刻准备保护您所爱的人。")

if ei == "no" and ns == "no" and ft == "no" and jp == "no" :
    print("您的mbti人格为ISTP。")
    print("您是大胆而务实的实验者，各种工具的大师。")

if ei == "no" and ns == "no" and ft == "yes" and jp == "no" :
    print("您的mbti人格为ISFP。")
    print("您是灵活有魅力的艺术家，时刻准备着探索和体验新鲜事物。")

print("感谢您的配合。")