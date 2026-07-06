from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

demo_services = [

        {
    "resource_type": "Service",
    "service_name": "Income Certificate",
    "service_category": "Certificate",
    "government_level": "State",
    "state": "Jharkhand",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Apply for an Income Certificate required for scholarships and government schemes.",
    "required_documents": """Aadhaar Card
Residence Certificate
Income Proof
Passport Size Photograph""",
    "eligibility": "Resident of Jharkhand",
    "processing_time": "7-15 Days",
    "fee": "As per Government Rules",
    "official_link": "https://jharsewa.jharkhand.gov.in",
    "apply_link": "https://jharsewa.jharkhand.gov.in",
    "source": "Jharkhand e-District",
    "verified": 1,
    "last_updated": today
},

        {
    "resource_type": "Service",
    "service_name": "Caste Certificate",
    "service_category": "Certificate",
    "government_level": "State",
    "state": "Jharkhand",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Apply for a Caste Certificate for reservation and government benefits.",
    "required_documents": """Aadhaar Card
Residence Certificate
Identity Proof
Passport Size Photograph""",
    "eligibility": "Eligible SC/ST/OBC residents of Jharkhand",
    "processing_time": "15-30 Days",
    "fee": "As per Government Rules",
    "official_link": "https://jharsewa.jharkhand.gov.in",
    "apply_link": "https://jharsewa.jharkhand.gov.in",
    "source": "Jharkhand e-District",
    "verified": 1,
    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Residence Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Jharkhand",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Residence Certificate issued by the Government of Jharkhand for education, employment and various government schemes.",

    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Self Declaration (if applicable)""",

    "eligibility": "Residents of Jharkhand meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://jharsewa.jharkhand.gov.in",

    "apply_link": "https://jharsewa.jharkhand.gov.in",

    "source": "Jharkhand e-District (JharSewa)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",

    "service_name": "Passport",

    "service_category": "Travel Document",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Indian Passport for international travel, higher education, employment and official purposes.",

    "required_documents": """Aadhaar Card
Proof of Address
Proof of Date of Birth
Passport Size Photograph""",

    "eligibility": "Indian citizen with valid identity and address proof.",

    "processing_time": "Typically 30–45 working days (may vary)",

    "fee": "As per Passport Seva fee structure",

    "official_link": "https://www.passportindia.gov.in",

    "apply_link": "https://www.passportindia.gov.in",

    "source": "Passport Seva",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",
    "service_name": "Aadhaar Card",
    "service_category": "Identity Document",
    "government_level": "Central",
    "state": "All States",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Enroll for a new Aadhaar Card or update Aadhaar details.",
    "required_documents": """Proof of Identity
Proof of Address
Proof of Date of Birth""",
    "eligibility": "Resident of India",
    "processing_time": "7-30 Days",
    "fee": "Free (Standard Services)",
    "official_link": "https://uidai.gov.in",
    "apply_link": "https://myaadhaar.uidai.gov.in",
    "source": "UIDAI",
    "verified": 1,
    "last_updated": today
},


        {
    "resource_type": "Service",

    "service_name": "PAN Card",

    "service_category": "Tax Identification",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Permanent Account Number (PAN) issued by the Income Tax Department for taxation, financial transactions and identity verification.",

    "required_documents": """Proof of Identity
Proof of Address
Proof of Date of Birth
Recent Passport Size Photograph""",

    "eligibility": "Any eligible individual or entity requiring a Permanent Account Number under Income Tax rules.",

    "processing_time": "Typically 15–20 working days (may vary)",

    "fee": "As per Government prescribed PAN application fee",

    "official_link": "https://www.onlineservices.nsdl.com/paam/endUserRegisterContact.html",

    "apply_link": "https://www.onlineservices.nsdl.com/paam/endUserRegisterContact.html",

    "source": "Income Tax Department / Protean eGov",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",

    "service_name": "DigiLocker",

    "service_category": "Digital Document Wallet",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Access, store, verify and share government-issued digital documents securely through DigiLocker.",

    "required_documents": """Aadhaar Number
Mobile Number linked with Aadhaar""",

    "eligibility": "Any Indian resident with a valid Aadhaar number and mobile number linked to Aadhaar.",

    "processing_time": "Instant after successful registration",

    "fee": "Free",

    "official_link": "https://www.digilocker.gov.in",

    "apply_link": "https://www.digilocker.gov.in",

    "source": "Ministry of Electronics and Information Technology (MeitY)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",

    "service_name": "ABHA Health ID",

    "service_category": "Digital Health",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Create an Ayushman Bharat Health Account (ABHA) to securely store, access and share your digital health records across participating healthcare providers in India.",

    "required_documents": """Aadhaar Number
OR
Mobile Number""",

    "eligibility": "Any resident of India can voluntarily create an ABHA Health ID.",

    "processing_time": "Instant after successful verification",

    "fee": "Free",

    "official_link": "https://abha.abdm.gov.in",

    "apply_link": "https://abha.abdm.gov.in",

    "source": "Ayushman Bharat Digital Mission (ABDM)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",
    "service_name": "Voter ID",
    "service_category": "Identity Document",
    "government_level": "Central",
    "state": "All States",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Apply for a Voter ID card or update electoral details.",
    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph""",
    "eligibility": "Indian Citizen aged 18 years or above",
    "processing_time": "15-30 Days",
    "fee": "Free",
    "official_link": "https://voters.eci.gov.in",
    "apply_link": "https://voters.eci.gov.in",
    "source": "Election Commission of India",
    "verified": 1,
    "last_updated": today
},

        {
    "resource_type": "Service",
    "service_name": "Driving Licence",
    "service_category": "Identity Document",
    "government_level": "Central",
    "state": "All States",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Apply for a Learner's Licence or Permanent Driving Licence.",
    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Learner Licence (if applicable)""",
    "eligibility": "Eligible age as per Motor Vehicles Act",
    "processing_time": "15-30 Days",
    "fee": "As per State Government Rules",
    "official_link": "https://parivahan.gov.in",
    "apply_link": "https://parivahan.gov.in",
    "source": "Ministry of Road Transport and Highways",
    "verified": 1,
    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Birth Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Jharkhand",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Birth Certificate issued by the Government of Jharkhand for identity, education, passport and other official purposes.",

    "required_documents": """Hospital Birth Record (if available)
Parents' Identity Proof
Address Proof
Passport Size Photograph (if applicable)""",

    "eligibility": "Births registered in Jharkhand as per the applicable registration rules.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://jharsewa.jharkhand.gov.in",

    "apply_link": "https://jharsewa.jharkhand.gov.in",

    "source": "Jharkhand e-District (JharSewa)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Scholarship",

    "service_name": "e-Kalyan Scholarship",

    "service_category": "Education",

    "government_level": "State",

    "state": "Jharkhand",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides Pre-Matric and Post-Matric scholarships to eligible students of Jharkhand through the e-Kalyan portal.",

    "required_documents": """Aadhaar Card
Caste Certificate
Income Certificate
Bonafide Certificate
Previous Academic Marksheet
Bank Account Details
Passport Size Photograph""",

    "eligibility": "Permanent residents of Jharkhand belonging to eligible categories as per the scholarship guidelines and studying in recognized institutions.",

    "processing_time": "Varies depending on the scholarship cycle",

    "fee": "Free",

    "official_link": "https://ekalyan.cgg.gov.in",

    "apply_link": "https://ekalyan.cgg.gov.in",

    "source": "Department of Scheduled Tribe, Scheduled Caste, Minority and Backward Class Welfare, Government of Jharkhand",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Women Welfare Scheme",

    "service_name": "Mukhyamantri Maiya Samman Yojana",

    "service_category": "Women Welfare",

    "government_level": "State",

    "state": "Jharkhand",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides financial assistance to eligible women of Jharkhand to improve their financial security and support household needs.",

    "required_documents": """Aadhaar Card
Ration Card
Bank Account Details
Mobile Number
Residence Proof
Passport Size Photograph""",

    "eligibility": "Eligible women residents of Jharkhand as notified under the scheme guidelines.",

    "processing_time": "Varies after successful verification",

    "fee": "Free",

    "official_link": "https://mmmsy.jharkhand.gov.in",

    "apply_link": "https://mmmsy.jharkhand.gov.in",

    "source": "Government of Jharkhand",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Income Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Income Certificate issued by the Government of Bihar for scholarships, educational admissions, government schemes and other official purposes.",

    "required_documents": """Aadhaar Card
Residence Certificate
Income Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Bihar meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://serviceonline.bihar.gov.in",

    "apply_link": "https://serviceonline.bihar.gov.in",

    "source": "RTPS / ServicePlus Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Caste Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Caste Certificate issued by the Government of Bihar for reservation, scholarships and various government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Certificate
Identity Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Bihar belonging to eligible SC, ST or OBC categories as per Government rules.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://serviceonline.bihar.gov.in",

    "apply_link": "https://serviceonline.bihar.gov.in",

    "source": "RTPS / ServicePlus Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Residence Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Residence Certificate issued by the Government of Bihar for education, employment, government schemes and other official purposes.",

    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Self Declaration (if applicable)""",

    "eligibility": "Permanent residents of Bihar meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://serviceonline.bihar.gov.in",

    "apply_link": "https://serviceonline.bihar.gov.in",

    "source": "RTPS / ServicePlus Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Economically Weaker Section (EWS) Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Economically Weaker Section (EWS) Certificate issued by the Government of Bihar for reservation in education and government employment.",

    "required_documents": """Aadhaar Card
Residence Certificate
Income Certificate
Passport Size Photograph""",

    "eligibility": "Permanent residents of Bihar belonging to the Economically Weaker Section as per Government guidelines.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://serviceonline.bihar.gov.in",

    "apply_link": "https://serviceonline.bihar.gov.in",

    "source": "RTPS / ServicePlus Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Character Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Character Certificate issued by the Government of Bihar for educational admissions, employment and other official purposes.",

    "required_documents": """Aadhaar Card
Identity Proof
Residence Certificate
Passport Size Photograph
Supporting Documents (if applicable)""",

    "eligibility": "Permanent residents of Bihar meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://serviceonline.bihar.gov.in",

    "apply_link": "https://serviceonline.bihar.gov.in",

    "source": "RTPS / ServicePlus Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Education Loan",

    "service_name": "Bihar Student Credit Card Scheme",

    "service_category": "Higher Education",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides education loans to eligible students of Bihar for pursuing higher education in recognized institutions.",

    "required_documents": """Aadhaar Card
Residence Certificate
12th Marksheet
Admission Letter
Income Certificate (if applicable)
Bank Account Details
Passport Size Photograph""",

    "eligibility": "Permanent residents of Bihar who have secured admission to a recognized higher education institution as per the scheme guidelines.",

    "processing_time": "Usually processed after successful document verification.",

    "fee": "Free",

    "official_link": "https://www.7nishchay-yuvaupmission.bihar.gov.in",

    "apply_link": "https://www.7nishchay-yuvaupmission.bihar.gov.in",

    "source": "Education Department, Government of Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Women Welfare Scheme",

    "service_name": "Mukhyamantri Kanya Utthan Yojana",

    "service_category": "Education & Women Empowerment",

    "government_level": "State",

    "state": "Bihar",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides financial assistance to eligible girl students of Bihar at different stages of education to encourage higher education and women's empowerment.",

    "required_documents": """Aadhaar Card
Residence Certificate
Educational Qualification Certificate
Bank Account Details
Passport Size Photograph
Mobile Number""",

    "eligibility": "Eligible female students who are permanent residents of Bihar and meet the scheme guidelines.",

    "processing_time": "Varies depending on verification and approval process.",

    "fee": "Free",

    "official_link": "https://medhasoft.bih.nic.in",

    "apply_link": "https://medhasoft.bih.nic.in",

    "source": "Education Department, Government of Bihar",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Income Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Uttar Pradesh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Income Certificate issued by the Government of Uttar Pradesh for scholarships, educational admissions, government schemes and other official purposes.",

    "required_documents": """Aadhaar Card
Residence Proof
Income Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Uttar Pradesh meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.up.gov.in",

    "apply_link": "https://edistrict.up.gov.in",

    "source": "UP eDistrict / eSathi",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Caste Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Uttar Pradesh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Caste Certificate issued by the Government of Uttar Pradesh for reservation, scholarships and various government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Certificate
Identity Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Uttar Pradesh belonging to eligible SC, ST or OBC categories as per Government rules.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.up.gov.in",

    "apply_link": "https://edistrict.up.gov.in",

    "source": "UP eDistrict / eSathi",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Residence Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Uttar Pradesh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Residence Certificate issued by the Government of Uttar Pradesh for education, employment, government schemes and other official purposes.",

    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Self Declaration (if applicable)""",

    "eligibility": "Permanent residents of Uttar Pradesh meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.up.gov.in",

    "apply_link": "https://edistrict.up.gov.in",

    "source": "UP eDistrict / eSathi",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Scholarship",

    "service_name": "UP Scholarship",

    "service_category": "Education",

    "government_level": "State",

    "state": "Uttar Pradesh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides Pre-Matric and Post-Matric scholarships to eligible students of Uttar Pradesh through the official scholarship portal.",

    "required_documents": """Aadhaar Card
Income Certificate
Caste Certificate (if applicable)
Educational Qualification Proof
Bank Account Details
Passport Size Photograph""",

    "eligibility": "Students who are permanent residents of Uttar Pradesh and meet the eligibility criteria of the respective scholarship.",

    "processing_time": "Varies depending on the scholarship cycle.",

    "fee": "Free",

    "official_link": "https://scholarship.up.gov.in",

    "apply_link": "https://scholarship.up.gov.in",

    "source": "Government of Uttar Pradesh",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Entrepreneurship",

    "service_name": "One District One Product (ODOP)",

    "service_category": "Business & MSME",

    "government_level": "State",

    "state": "Uttar Pradesh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Promotes district-specific traditional products by providing financial assistance, skill development, marketing support and entrepreneurship opportunities.",

    "required_documents": """Aadhaar Card
Identity Proof
Business Details (if applicable)
Bank Account Details
Passport Size Photograph""",

    "eligibility": "Eligible residents, artisans, entrepreneurs and MSMEs of Uttar Pradesh as per scheme guidelines.",

    "processing_time": "Varies depending on the selected component of the scheme.",

    "fee": "Free",

    "official_link": "https://odopup.in",

    "apply_link": "https://odopup.in",

    "source": "Government of Uttar Pradesh",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Income Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Odisha",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Income Certificate issued by the Government of Odisha for scholarships, educational admissions and various government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Proof
Income Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Odisha meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.odisha.gov.in",

    "apply_link": "https://edistrict.odisha.gov.in",

    "source": "Odisha e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Caste Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Odisha",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Caste Certificate issued by the Government of Odisha for reservation, scholarships and government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Certificate
Identity Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Odisha belonging to eligible SC, ST or SEBC categories.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.odisha.gov.in",

    "apply_link": "https://edistrict.odisha.gov.in",

    "source": "Odisha e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Residence Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Odisha",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Residence Certificate issued by the Government of Odisha for education, employment and various government services.",

    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Self Declaration (if applicable)""",

    "eligibility": "Permanent residents of Odisha meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.odisha.gov.in",

    "apply_link": "https://edistrict.odisha.gov.in",

    "source": "Odisha e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Scholarship",

    "service_name": "Odisha State Scholarship Portal",

    "service_category": "Education",

    "government_level": "State",

    "state": "Odisha",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides access to various pre-matric, post-matric and higher education scholarships offered by the Government of Odisha.",

    "required_documents": """Aadhaar Card
Income Certificate
Caste Certificate (if applicable)
Educational Qualification Proof
Bank Account Details""",

    "eligibility": "Students who are permanent residents of Odisha and meet the eligibility criteria of the respective scholarship.",

    "processing_time": "Varies depending on the scholarship scheme.",

    "fee": "Free",

    "official_link": "https://scholarship.odisha.gov.in",

    "apply_link": "https://scholarship.odisha.gov.in",

    "source": "Government of Odisha",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Farmer Welfare Scheme",

    "service_name": "KALIA Scheme",

    "service_category": "Agriculture",

    "government_level": "State",

    "state": "Odisha",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides financial assistance, livelihood support and insurance benefits to eligible farmers and landless agricultural households in Odisha.",

    "required_documents": """Aadhaar Card
Bank Account Details
Residence Proof
Land Records (if applicable)""",

    "eligibility": "Eligible farmers and landless agricultural households of Odisha as per Government guidelines.",

    "processing_time": "Varies depending on verification and approval.",

    "fee": "Free",

    "official_link": "https://kalia.odisha.gov.in",

    "apply_link": "https://kalia.odisha.gov.in",

    "source": "Government of Odisha",

    "verified": 1,

    "last_updated": today
},


        {
    "resource_type": "Document",

    "service_name": "Income Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Chhattisgarh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for an Income Certificate issued by the Government of Chhattisgarh for scholarships, educational admissions and various government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Proof
Income Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Chhattisgarh meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.cgstate.gov.in",

    "apply_link": "https://edistrict.cgstate.gov.in",

    "source": "Chhattisgarh e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Caste Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Chhattisgarh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Caste Certificate issued by the Government of Chhattisgarh for reservation, scholarships and government welfare schemes.",

    "required_documents": """Aadhaar Card
Residence Certificate
Identity Proof
Passport Size Photograph""",

    "eligibility": "Permanent residents of Chhattisgarh belonging to eligible SC, ST or OBC categories.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.cgstate.gov.in",

    "apply_link": "https://edistrict.cgstate.gov.in",

    "source": "Chhattisgarh e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Document",

    "service_name": "Residence Certificate",

    "service_category": "Certificate",

    "government_level": "State",

    "state": "Chhattisgarh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Apply for a Residence Certificate issued by the Government of Chhattisgarh for education, employment and various government services.",

    "required_documents": """Aadhaar Card
Address Proof
Passport Size Photograph
Self Declaration (if applicable)""",

    "eligibility": "Permanent residents of Chhattisgarh meeting the prescribed eligibility criteria.",

    "processing_time": "Usually 7–15 working days",

    "fee": "As per Government rules",

    "official_link": "https://edistrict.cgstate.gov.in",

    "apply_link": "https://edistrict.cgstate.gov.in",

    "source": "Chhattisgarh e-District",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Women Welfare Scheme",

    "service_name": "Mahtari Vandan Yojana",

    "service_category": "Women Welfare",

    "government_level": "State",

    "state": "Chhattisgarh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides monthly financial assistance to eligible women of Chhattisgarh through Direct Benefit Transfer (DBT).",

    "required_documents": """Aadhaar Card
Residence Certificate
Bank Account Details
Mobile Number
Passport Size Photograph""",

    "eligibility": "Eligible women who are permanent residents of Chhattisgarh as per the scheme guidelines.",

    "processing_time": "Varies depending on verification and approval.",

    "fee": "Free",

    "official_link": "https://mahtarivandan.cgstate.gov.in",

    "apply_link": "https://mahtarivandan.cgstate.gov.in",

    "source": "Women and Child Development Department, Government of Chhattisgarh",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Land Records",

    "service_name": "Bhuiyan (Land Records)",

    "service_category": "Land & Property",

    "government_level": "State",

    "state": "Chhattisgarh",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Access digitized land records, B-I and P-II records and other land-related information online.",

    "required_documents": """Land Details (Khasra/Survey Number if applicable)""",

    "eligibility": "Available for citizens seeking land record information in Chhattisgarh.",

    "processing_time": "Instant (Online)",

    "fee": "Free (Viewing records)",

    "official_link": "https://bhuiyan.cg.nic.in",

    "apply_link": "https://bhuiyan.cg.nic.in",

    "source": "Revenue Department, Government of Chhattisgarh",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Service",
    "service_name": "EWS Certificate",
    "service_category": "Certificate",
    "government_level": "State",
    "state": "Jharkhand",
    "district": "",
    "block": "",
    "gram_panchayat": "",
    "description": "Apply for an Economically Weaker Section (EWS) Certificate for reservation benefits.",
    "required_documents": """Aadhaar Card
Income Certificate
Residence Certificate
Passport Size Photograph""",
    "eligibility": "Eligible Economically Weaker Section residents",
    "processing_time": "15-30 Days",
    "fee": "As per Government Rules",
    "official_link": "https://jharsewa.jharkhand.gov.in",
    "apply_link": "https://jharsewa.jharkhand.gov.in",
    "source": "Jharkhand e-District",
    "verified": 1,
    "last_updated": today
},

        {
    "resource_type": "Health Scheme",

    "service_name": "Ayushman Bharat Pradhan Mantri Jan Arogya Yojana (PM-JAY)",

    "service_category": "Healthcare",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides eligible beneficiary families with cashless health insurance coverage for secondary and tertiary healthcare at empanelled hospitals across India.",

    "required_documents": """Aadhaar Card (if available)
Ration Card (if applicable)
Family Identification Documents
Mobile Number""",

    "eligibility": "Families eligible under the Ayushman Bharat PM-JAY beneficiary database as per Government guidelines.",

    "processing_time": "Eligibility verification and e-card generation are generally completed within a few minutes after successful verification.",

    "fee": "Free",

    "official_link": "https://beneficiary.nha.gov.in",

    "apply_link": "https://beneficiary.nha.gov.in",

    "source": "National Health Authority",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Financial Scheme",

    "service_name": "Pradhan Mantri Jan Dhan Yojana (PMJDY)",

    "service_category": "Financial Inclusion",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides access to basic banking services through zero-balance savings accounts along with financial inclusion benefits such as RuPay Debit Card and Direct Benefit Transfer (DBT).",

    "required_documents": """Aadhaar Card (preferred)
OR
Any Officially Valid Document (OVD)
Passport Size Photograph
Mobile Number""",

    "eligibility": "Any Indian citizen aged 10 years or above who does not already have a basic savings bank account.",

    "processing_time": "Usually the account is opened within 1–7 working days after successful verification.",

    "fee": "Free",

    "official_link": "https://pmjdy.gov.in",

    "apply_link": "https://pmjdy.gov.in",

    "source": "Department of Financial Services",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Pension Scheme",

    "service_name": "Atal Pension Yojana (APY)",

    "service_category": "Social Security",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "A voluntary pension scheme that helps eligible citizens build a guaranteed monthly pension after the age of 60 through regular contributions.",

    "required_documents": """Aadhaar Card
Savings Bank Account
Mobile Number""",

    "eligibility": "Indian citizens aged 18 to 40 years with a savings bank account can enroll as per Government guidelines.",

    "processing_time": "Usually activated within a few working days after successful registration.",

    "fee": "No registration fee. Periodic contributions depend on the selected pension amount and age of enrollment.",

    "official_link": "https://www.npscra.nsdl.co.in/scheme-details.php",

    "apply_link": "https://www.npscra.nsdl.co.in/scheme-details.php",

    "source": "Pension Fund Regulatory and Development Authority (PFRDA)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Entrepreneurship",

    "service_name": "Startup India",

    "service_category": "Business & Innovation",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "A flagship initiative of the Government of India that supports startups through recognition, tax benefits, funding support, mentorship, learning resources and easier regulatory compliance.",

    "required_documents": """Business Incorporation Certificate
PAN Card
Authorized Signatory Details
Business Information
Supporting Documents (if applicable)""",

    "eligibility": "Startups meeting the eligibility criteria prescribed under the Startup India initiative.",

    "processing_time": "Recognition is generally processed within a few working days after successful verification.",

    "fee": "Free",

    "official_link": "https://www.startupindia.gov.in",

    "apply_link": "https://www.startupindia.gov.in",

    "source": "Department for Promotion of Industry and Internal Trade (DPIIT)",

    "verified": 1,

    "last_updated": today
},

        {
    "resource_type": "Internship",

    "service_name": "PM Internship Scheme",

    "service_category": "Career & Skill Development",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides internship opportunities to eligible youth in leading companies across India to enhance practical skills and improve employability.",

    "required_documents": """Aadhaar Card
Educational Qualification Proof
Mobile Number
Email ID
Passport Size Photograph
Bank Account Details""",

    "eligibility": "Eligible Indian youth as per the latest PM Internship Scheme guidelines.",

    "processing_time": "As per internship selection schedule",

    "fee": "Free",

    "official_link": "https://pminternship.mca.gov.in",

    "apply_link": "https://pminternship.mca.gov.in",

    "source": "Ministry of Corporate Affairs",

    "verified": 1,

    "last_updated": today
},

    {
    "resource_type": "Scholarship",

    "service_name": "National Scholarship Portal (NSP)",

    "service_category": "Education",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "A unified online platform for students to apply for various Central and State Government scholarships through a single portal.",

    "required_documents": """Aadhaar Card
Educational Qualification Proof
Income Certificate (if applicable)
Caste Certificate (if applicable)
Bank Account Details
Passport Size Photograph""",

    "eligibility": "Students meeting the eligibility criteria of the respective scholarship available on the National Scholarship Portal.",

    "processing_time": "Varies depending on the scholarship",

    "fee": "Free",

    "official_link": "https://scholarships.gov.in",

    "apply_link": "https://scholarships.gov.in",

    "source": "National Scholarship Portal",

    "verified": 1,

    "last_updated": today
},

    {
    "resource_type": "Career Service",

    "service_name": "National Career Service (NCS)",

    "service_category": "Employment",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "A Government of India career platform that connects job seekers with employers, provides career guidance, skill development information and employment opportunities.",

    "required_documents": """Aadhaar Card
Educational Qualification Proof
Resume (if applicable)
Mobile Number
Email ID""",

    "eligibility": "Any Indian citizen seeking employment, career guidance or skill development opportunities.",

    "processing_time": "Registration is usually completed instantly.",

    "fee": "Free",

    "official_link": "https://www.ncs.gov.in",

    "apply_link": "https://www.ncs.gov.in",

    "source": "Ministry of Labour & Employment",

    "verified": 1,

    "last_updated": today
},

    {
    "resource_type": "Skill Development",

    "service_name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY)",

    "service_category": "Skill Development & Training",

    "government_level": "Central",

    "state": "",

    "district": "",

    "block": "",

    "gram_panchayat": "",

    "description": "Provides industry-relevant skill training, certification and employment support to improve the employability of Indian youth.",

    "required_documents": """Aadhaar Card
Identity Proof
Educational Qualification Proof (if applicable)
Bank Account Details
Mobile Number
Passport Size Photograph""",

    "eligibility": "Indian citizens meeting the eligibility criteria of the respective PMKVY training program.",

    "processing_time": "Varies depending on the selected training program",

    "fee": "Free for eligible candidates under approved training programs",

    "official_link": "https://www.pmkvyofficial.org",

    "apply_link": "https://www.pmkvyofficial.org",

    "source": "Ministry of Skill Development & Entrepreneurship",

    "verified": 1,

    "last_updated": today
},

        

        

    ]