# -*- coding: utf-8 -*-
"""
Created on Tue Apr 16 14:54:04 2024

@author: bhara
"""

# import modules
import qrcode
from PIL import Image


def qrcode_generator(url):
    # taking image which user wants 
    # in the QR code center
    Logo_link = 'image-copy.jpg'

    logo = Image.open(Logo_link)

    # taking base width
    basewidth = 100

    # adjust image size
    wpercent = (basewidth/float(logo.size[0]))
    hsize = int((float(logo.size[1])*float(wpercent)))
    logo = logo.resize((basewidth, hsize), Image.ANTIALIAS)
    QRcode = qrcode.QRCode(
    	error_correction=qrcode.constants.ERROR_CORRECT_H
    )

    # adding URL or text to QRcode
    QRcode.add_data(url)

    # generating QR code
    QRcode.make()

    # taking color name from user
    QRcolor = 'Black'

    # adding color to QR code
    QRimg = QRcode.make_image(
    	fill_color=QRcolor, back_color="white").convert('RGB')

    # set size of QR code
    pos = ((QRimg.size[0] - logo.size[0]) // 2,
    	(QRimg.size[1] - logo.size[1]) // 2)
    QRimg.paste(logo, pos)

    
    #filename = url.split('/')[4].split('?')[0].replace('-', '_') + '.png';
    filename = url + '.png'    
    print(filename)
    # save the QR code generated
    QRimg.save('invited-people-codes/' + filename)

    print('QR code generated!')


# taking url or text

url_array = [
    "LC001 - Rajamani Shankar - BharatRohan Airborne Innovations Limited",
    "LC002 - Mayank Rajesh Mamania - Mavira AMC LLP",
    "LC003 - Hitesh Mohan Patel - Fundingtouchindia.com",
    "LC004 - Dr Alka J Dangash - BharatRohan Airborne Innovations Limited",
    "LC005 - sarita bahl - BharatRohan Airborne Innovations Limited",
    "LC006 - vivek kumar - Venture Garage",
    "LC007 - Mohit Jain - CORPNINJA ADVISORS PRIVATE LIMITED",
    "LC008 - GAURAV MADAAN - HDFC BANK LTD",
    "LC009 - Abhyuday Tandon - Caspian Debt",
    "LC010 - Abhishek Yadav - Caspian Debt",
    "LC011 - Kalpana Sastry R. - Former Joint Director ICAR naarm",
    "LC012 - Nupur Bhardwaj - LECIN - Let’s Educate Children In Need",
    "LC013 - Aravind Mokkapati - GDroit Advocates",
    "LC014 - Tejaram Choudhary - BharatRohan Airborne Innovations Limited",
    "LC015 - Preety Rajput - HDFC Bank Ltd",
    "LC016 - Saumitra Pandey - Family & Friends",
    "LC017 - Anurag Prakash - Family & Friends",
    "LC018 - Vineet Singh - Family & Friends",
    "LC019 - Shivam Mishra - Family & Friends",
    "LC020 - Saurabh Pandey - Family & Friends",
    "LC021 - Aditi Pareek - Villgro",
    "LC022 - PREETI JAIN - JAIN PREETI & CO",
    "LC023 - Girish Wadhawan - IDFC FIRST Bank Limited",
    "LC024 - Yukti Sharma - IDFC FIRST Bank Limited",
    "LC025 - Shubham Arora - IDFC FIRST Bank Limited",
    "LC026 - Rakesh Kumar - BharatRohan Airborne Innovations Limited",
    "LC027 - Atendra Kumar Verma - BharatRohan Airborne Innovations Limited",
    "LC028 - Pawan Kumar - BharatRohan Airborne Innovations Limited",
    "LC029 - Rajesh Kumar Verma - BharatRohan Airborne Innovations Limited",
    "LC030 - Ambar Singh - BharatRohan Airborne Innovations Limited",
    "LC031 - Ramanand Verma - BharatRohan Airborne Innovations Limited",
    "LC032 - Satish Kumar - BharatRohan Airborne Innovations Limited",
    "LC033 - Devashish Gupta - RevX Capital",
    "LC034 - Vaibhav Vashistha - CIIE INITIATIVES",
    "LC035 - Shubhra Mishra - Family & Friends",
    "LC036 - Sadhana Pandey - Family & Friends",
    "LC037 - BO Sadhana Pandey - Family & Friends",
    "LC038 - Mamta K - Family & Friends",
    "LC039 - Vimal Kumar Verma - BharatRohan Airborne Innovations Limited",
    "LC040 - Suraj Kumar - BharatRohan Airborne Innovations Limited",
    "LC041 - Anurag Kumar Verma - BharatRohan Airborne Innovations Limited",
    "LC042 - Lav kumar - BharatRohan Airborne Innovations Limited",
    "LC043 - Ashish Kumar - BharatRohan Airborne Innovations Limited",
    "LC044 - Rajveer kumar - BharatRohan Airborne Innovations Limited",
    "LC045 - Tushar Pawar - BharatRohan Airborne Innovations Limited",
    "LC046 - Rajuram Patel - BharatRohan Airborne Innovations Limited",
    "LC047 - Govind Solanki - BharatRohan Airborne Innovations Limited",
    "LC048 - Aakansha Singh - BharatRohan Airborne Innovations Limited",
    "LC049 - Ved Prakash - BharatRohan Airborne Innovations Limited",
    "LC050 - Surabhi Sharma - BharatRohan Airborne Innovations Limited",
    "LC051 - Amandeep Panwar - BharatRohan Airborne Innovations Limited",
    "LC052 - Rishabh Choudhary - BharatRohan Airborne Innovations Limited",
    "LC053 - Vaishali Sharma - BharatRohan Airborne Innovations Limited",
    "LC054 - Imtinenla I. Jamir - BharatRohan Airborne Innovations Limited",
    "LC055 - Ashwin Shaji - BharatRohan Airborne Innovations Limited",
    "LC056 - Manoj S - BharatRohan Airborne Innovations Limited",
    "LC057 - Pragati Joshi - BharatRohan Airborne Innovations Limited",
    "LC058 - Nitesh Dhakad - BharatRohan Airborne Innovations Limited",
    "LC059 - Paramita Das - BharatRohan Airborne Innovations Limited",
    "LC060 - Abhilash Pandey - BharatRohan Airborne Innovations Limited",
    "LC061 - Reethu Bhagwavi - BharatRohan Airborne Innovations Limited",
    "LC062 - Dhanjeet Yadav - BharatRohan Airborne Innovations Limited",
    "LC063 - Abhinav Srivastava - BharatRohan Airborne Innovations Limited",
    "LC064 - Prinsh Khare - BharatRohan Airborne Innovations Limited",
    "LC065 - Sagar Goel - BharatRohan Airborne Innovations Limited",
    "LC066 - Aryan Ghadge - BharatRohan Airborne Innovations Limited",
    "LC067 - Abu Talib - BharatRohan Airborne Innovations Limited",
    "LC068 - Nitesh Chaurasiya - BharatRohan Airborne Innovations Limited",
    "LC069 - Malay Kumar Modh - BharatRohan Airborne Innovations Limited",
    "LC070 - Jinendra Singh - Family & Friends",
    "LC071 - Akshay Saini - RevX Capital",
    "LC072 - Aditya Chowdhury - RevX Capital",
    "LC073 - Vipul - CIIE INITIATIVES",
    "LC074 - Chintan - CIIE INITIATIVES",
    "LC075 - Ritu Soni - JAIN PREETI & CO",
    "LC076 - Ankush Panwar - LECIN - Let’s Educate Children In Need",
    "LC077 - Rohit Kumar - LECIN - Let’s Educate Children In Need",
    "LC078 - Rajat Mohakud - HDFC Bank Ltd",
    "LC079 - Pulak Chaudhary - Family & Friends",
    "LC080 - Akshay Mehta - BharatRohan Airborne Innovations Limited",
    "LC081 - Harshaditya Gaur - BharatRohan Airborne Innovations Limited",
    "LC082 - Anubhav Ojha - BharatRohan Airborne Innovations Limited",
    "LC083 - Sanya Ramchandani - BharatRohan Airborne Innovations Limited",
    "LC084 - Sanchit Uppal - BharatRohan Airborne Innovations Limited",
    "LC085 - Ankit - BharatRohan Airborne Innovations Limited",
    "LC086 - Anand Agarwal - BharatRohan Airborne Innovations Limited",
    "LC092 - Archana Choudhary - Family & Friends",
    "LC093 - Preetika Jain - Family & Friends",
    "LC094 - Mukesh Panwar - Family & Friends",
    "LC095 - Savita Panwar - Family & Friends",
    "LC096 - Vandita Jain - Family & Friends",
    "LC097 - Parveen Jain - Family & Friends",
    "LC098 - Pratyush Jain - Family & Friends",
    "LC099 - Abha Jain - Family & Friends",
    "LC100 - Satendra Shukla - MAXVOLT ENERGY INDUSTRIES LIMITED",
    "LC101 - Vishal Gupta - Maxvolt Energy Industries Limited",
    "LC102 - VIJAY KUMAR - V K ASSOCIATES",
    "LC103 - VIJAY NADIMINTI - BharatRohan Airborne Innovations Limited",
    "LC104 - tulika bhatia - Venture Garage",
    "LC105 - Vikas Chaturvedi - Valuescent Consultancy",
    "LC106 - Chitwan Agrawal - Valuescent Consultancy",
    "LC107 - Paritosh Tripathi - a-IDEA",
    "LC108 - Khushal Juneja - Ennobel IP",
    "LC109 - Sanjana Pokhriyal - Ennobel IP",
    "LC110 - Lzafeer Ahmad - ",
    "LC111 - Sumit Saxena - Bombay Stock Exchange",
    "LC112 - Varun Gupta - Bombay Stock Exchange",
    "LC113 - Poonam Chand - Bombay Stock Exchange",
    "LC114 - Alok Gautam - Central Depository Services Ltd.",
    "LC115 - Narendra - National Securirities Depository Ltd.",
    "LC116 - Asha Aggarwal - Asha Aggarwal & Associates",
    "LC117 - Hemant Shah - Rikhav Securities Ltd.",
    "LC118 - Rajendra - Rikhav Securities Ltd.",
    "LC119 - Anant Thalnikar - Kotak Mahindra Bank Ltd.",
    "LC120 - Sumit Panchal - Kotak Mahindra Bank Ltd.",
    "LC121 - Shubham Wankhede - Kotak Mahindra Bank Ltd.",
    "LC122 - Keyur Shah - Keyur Shah & Associates",
    "LC123 - Rahul Prajapati - Keyur Shah & Associates",
    "LC124 - Dhruv Kanani - Keyur Shah & Associates",
    "LC125 - Sumit Patel - Keyur Shah & Associates"
]

for url in url_array:
    qrcode_generator(url)


