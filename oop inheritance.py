 # ✅ Single Inheriatnce

# class father:
#     def skill(self):
#         print("I can do code in Python")

# class son(father):
#     pass
#     def rok (self):
#         print("I can do many things")

#                         # x=father()
# y=son()
#                         # x.skill()
# y.skill()



# ✅ Topic: Hierarchical Inheritance

# class mom:
#     def cook(self):
#         print("I can cook food")

# class son(mom):
#     pass
# class daughter(mom):
#     pass

# x=son()
# y=daughter()
# x.cook()
# y.cook()

# ✅ Topic: Multilevel Inheritance

# class granpa:
#     def advice(self):
#         print("Always tell truth.")

# class father(granpa):
#     def teach(self):
#         print("Stay Honest.")

# class son(father):
#     pass

# obj=son()
# obj.advice()
# obj.teach()


# ✅ Topic: Multiple Inheritance

# class mother:
#     def hair(self):
#         print("I have nice hair")

# class father:
#     def eye(self):
#         print("I have beautiful eye")

# class girl(mother,father):
#     pass

# x=girl()
# x.hair()
# x.eye()


# ✅ Topic: Method Overloading (simulated in Python)
# Same method name, different arguments. (Python doesn’t support true overloading but we simulate it.)

# class ReportCard:
#     def marks(self, math=None, english=None):
#         if math is not None and english is not None:
#             print(f"Math: {math}, English: {english}")
#         elif math is not None:
#             print(f"Math: {math}")
#         else:
#             print("No marks given.")

# inno_report = ReportCard()
# inno_report.marks(90)
# inno_report.marks(90, 85)

# ✅ Topic: Method Overriding

# Just inheritance