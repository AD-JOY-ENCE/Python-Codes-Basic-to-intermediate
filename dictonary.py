#Allow us to store information
# Now we are going to convert 
# Jan -> January
# Mar -> March
#"Key": "Value",
monthConversions = {
  "Jan": "January", 
  "Feb": "February",
  "Mar": "March",
  "Apr": "April",
  "May": "May",
  "Jun": "June",
  "Jul": "July",
  "Aug": "August",
  "Sep": "September",
  "Oct": "October",
  "Nov": "November",
  "Dec": "December"
}
print(monthConversions["Apr"])



#or 
# print(monthConversions.get("Dec"))  is also work