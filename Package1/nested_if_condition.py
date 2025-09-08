

#condition

# if condition1:
#     body1
#
#     if condition2:
#         body2
#     else:
#         elsBody2
#
# else:
#     elsebody1

PEM=300

if PEM>=400:
    print("selected in prelium exam")

    MEM=500
    if MEM>=550:
        print("selected for Interview")
    else:
        print("Failed in MEM")

else:
    print("Failed in prelium exam")

#2nd Example

CS=499

if CS>=500:
    print("Free Delivery")
    if CS>=2000:
        print("additional 10% Discount")
    else:
        print("No discount")
else:
    print("Rs 50 charges while delivering")