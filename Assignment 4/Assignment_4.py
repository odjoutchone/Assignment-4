# -----------------------------------------------------------------
# Assignment Name: Assignment 4
# Name: Odjoutchone Sylvestre Tokou
# -----------------------------------------------------------------

strAnother = "YES"

while strAnother == "YES":

    # INPUTS 
    strSeason = str(input("Enter season (OFF, PEAK, STANDARD): "))
    intNumberOfDays = int(input("Enter number of rental days: "))
    strMember = str(input("AAA or AARP member? (YES or NO): "))
    strFloridian = str(input("Are you from Florida? (YES or NO): "))

    # CONSTANTS 
    dblOffSeasonRate = float(50.00)
    dblPeakSeasonRate = float(150.00)
    dblStandardSeasonRate = float(100.00)
    dblTaxRate = float(0.10)

    # VARIABLES 
    dblDailyRate = float(0.0)
    dblSubtotal = float(0.0)
    dblDiscountRate = float(0.0)
    dblTax = float(0.0)
    dblFinalTotal = float(0.0)

    # SEASON COST 
    if strSeason == "OFF":
        dblDailyRate = dblOffSeasonRate
    elif strSeason == "PEAK":
        dblDailyRate = dblPeakSeasonRate
    else:
        dblDailyRate = dblStandardSeasonRate

    dblSubtotal = dblDailyRate * intNumberOfDays

    # LENGTH OF STAY DISCOUNT 
    if intNumberOfDays > 30:
        dblDiscountRate = 0.10
    elif intNumberOfDays > 14:
        dblDiscountRate = 0.05

    # AAA / AARP DISCOUNT 
    if strMember == "YES":
        dblDiscountRate += 0.025

    dblSubtotal = dblSubtotal - (dblSubtotal * dblDiscountRate)

    # TAX 
    if strFloridian == "NO":
        dblTax = dblSubtotal * dblTaxRate

    dblFinalTotal = dblSubtotal + dblTax

    # FORMAT OUTPUTS 
    strSubtotal = "${:,.2f}".format(dblSubtotal)
    strTax = "${:,.2f}".format(dblTax)
    strFinalTotal = "${:,.2f}".format(dblFinalTotal)

    # DISPLAY 
    print("Subtotal:", strSubtotal)
    print("Tax:", strTax)
    print("Final Total:", strFinalTotal)

    # ANOTHER RENTAL 
    strAnother = str(input("\nAnother Rental? (YES or NO): "))

print("End Program")
