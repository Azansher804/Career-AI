# university_data.py - Sample Pakistani University Data with Province/City Filtering
# Purpose: Provide structured dataset of 25+ Pakistani universities with province/region,
# city filtering, career-based matching, and degree program information.
# Concepts: Lists of dictionaries, constants, data markers, modular data structure
# NOTE: This is sample data for demonstration. Verify accuracy before use.

# Province/Region definitions for Pakistan
PROVINCES = [
    {"key": "punjab", "name": "Punjab", "cities": [
        "Lahore", "Faisalabad", "Rawalpindi", "Multan", "Gujranwala",
        "Sialkot", "Bahawalpur", "Sargodha", "Rahim Yar Khan",
        "Gujrat", "Jhelum", "Sahiwal", "Pakpattan", "Kasur"
    ]},
    {"key": "sindh", "name": "Sindh", "cities": [
        "Karachi", "Hyderabad", "Sukkur", "Larkana", "Mirpur Khas",
        "Jamshoro", "Badin", "Thatta", "Kashmore", "Ghotki"
    ]},
    {"key": "kpk", "name": "Khyber Pakhtunkhwa", "cities": [
        "Peshawar", "Abbottabad", "Mardan", "Nowshera", "Swabi",
        "Kohat", "Dera Ismail Khan", "Charsadda", "Swat", "Bannu"
    ]},
    {"key": "balochistan", "name": "Balochistan", "cities": [
        "Quetta", "Gwadar", "Turbat", "Khuzdar", "Jafarabad",
        "Kachhi", "Loralai", "Mastung", "Pishin", "Qila Saifullah"
    ]},
    {"key": "islamabad", "name": "Islamabad Capital Territory", "cities": [
        "Islamabad"
    ]},
    {"key": "ajk", "name": "Azad Jammu and Kashmir", "cities": [
        "Muzaffarabad", "Mirpur", "Rawalakot", "Kotli", "Bagh"
    ]},
    {"key": "gilgit-baltistan", "name": "Gilgit-Baltistan", "cities": [
        "Gilgit", "Skardu", "Hunza", "Chilas"
    ]}
]

# Flatten city lookup: province key -> list of cities
PROVINCE_CITIES = {p["key"]: p["cities"] for p in PROVINCES}

# Major city to province mapping
CITY_PROVINCE_MAP = {}
for province_key, cities in PROVINCE_CITIES.items():
    for city in cities:
        CITY_PROVINCE_MAP[city.lower()] = province_key

# 25+ Accredited Universities in Pakistan
UNIVERSITIES = [
    {
        "name": "National University of Sciences and Technology (NUST)",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Biomedical Sciences", "degree": "BS", "level": "Undergraduate"},
            {"name": "Computer Engineering", "degree": "BE", "level": "Undergraduate"}
        ],
        "link": "https://admissions.nust.edu.pk"
    },
    {
        "name": "Lahore University of Management Sciences (LUMS)",
        "city": "Lahore",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Electrical Engineering", "degree": "BS EE", "level": "Undergraduate"},
            {"name": "Biological Sciences", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://admissions.lums.edu.pk"
    },
    {
        "name": "FAST - National University of Computer and Emerging Sciences",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Artificial Intelligence", "degree": "BS AI", "level": "Undergraduate"},
            {"name": "Data Science", "degree": "BS DS", "level": "Undergraduate"}
        ],
        "link": "https://admissions.fast.edu.pk"
    },
    {
        "name": "Aga Khan University",
        "city": "Karachi",
        "province": "Sindh",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Nursing", "degree": "BS Nursing", "level": "Undergraduate"},
            {"name": "Biological Sciences", "degree": "BS", "level": "Undergraduate"},
            {"name": "Public Health", "degree": "MPH", "level": "Graduate"}
        ],
        "link": "https://admissions.aku.edu"
    },
    {
        "name": "King Edward Medical University (KEMU)",
        "city": "Lahore",
        "province": "Punjab",
        "programs": [
            {"name": "Medicine & Surgery", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Physiotherapy", "degree": "DPT", "level": "Undergraduate"},
            {"name": "Medical Imaging Technology", "degree": "BS MIT", "level": "Undergraduate"}
        ],
        "link": "https://kemu.edu.pk/admissions"
    },
    {
        "name": "Dow University of Health Sciences (DUHS)",
        "city": "Karachi",
        "province": "Sindh",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Dental Surgery", "degree": "BDS", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://duhs.edu.pk/admissions"
    },
    {
        "name": "University of the Punjab",
        "city": "Lahore",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Biochemistry", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://pu.edu.pk/admissions"
    },
    {
        "name": "University of Karachi",
        "city": "Karachi",
        "province": "Sindh",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"},
            {"name": "Microbiology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://www.ku.edu.pk/admissions"
    },
    {
        "name": "COMSATS University Islamabad",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Bioinformatics", "degree": "BS BI", "level": "Undergraduate"},
            {"name": "Computer Engineering", "degree": "BS CE", "level": "Undergraduate"}
        ],
        "link": "https://admissions.comsats.edu.pk"
    },
    {
        "name": "Ghulam Ishaq Khan Institute (GIKI)",
        "city": "Swabi",
        "province": "Khyber Pakhtunkhwa",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Artificial Intelligence", "degree": "BS AI", "level": "Undergraduate"},
            {"name": "Computer Engineering", "degree": "BS CE", "level": "Undergraduate"}
        ],
        "link": "https://admissions.giki.edu.pk"
    },
    {
        "name": "NED University of Engineering and Technology",
        "city": "Karachi",
        "province": "Sindh",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Computer Systems Engineering", "degree": "BE", "level": "Undergraduate"},
            {"name": "Biomedical Engineering", "degree": "BE", "level": "Undergraduate"}
        ],
        "link": "https://admissions.neduet.edu.pk"
    },
    {
        "name": "University of Engineering and Technology (UET) Lahore",
        "city": "Lahore",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Computer Engineering", "degree": "BSc CE", "level": "Undergraduate"},
            {"name": "Biomedical Engineering", "degree": "BSc BME", "level": "Undergraduate"}
        ],
        "link": "https://uetl.edu.pk/admissions"
    },
    {
        "name": "Quaid-i-Azam University",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Biochemistry", "degree": "BS", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"},
            {"name": "Bioinformatics", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://qau.edu.pk/admissions"
    },
    {
        "name": "National University of Modern Languages (NUML)",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Information Technology", "degree": "BS IT", "level": "Undergraduate"}
        ],
        "link": "https://numl.edu.pk/admissions"
    },
    {
        "name": "Khyber Medical University (KMU)",
        "city": "Peshawar",
        "province": "Khyber Pakhtunkhwa",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Dental Surgery", "degree": "BDS", "level": "Undergraduate"},
            {"name": "Physical Therapy", "degree": "DPT", "level": "Undergraduate"},
            {"name": "Nursing", "degree": "BS Nursing", "level": "Undergraduate"}
        ],
        "link": "https://kmu.edu.pk/admissions"
    },
    {
        "name": "University of Peshawar",
        "city": "Peshawar",
        "province": "Khyber Pakhtunkhwa",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://uop.edu.pk/admissions"
    },
    {
        "name": "Bolan University of Medical and Health Sciences",
        "city": "Quetta",
        "province": "Balochistan",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Dental Surgery", "degree": "BDS", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"}
        ],
        "link": "https://bumhs.edu.pk/admissions"
    },
    {
        "name": "BUITEMS (Balochistan University of IT & Management Sciences)",
        "city": "Quetta",
        "province": "Balochistan",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://buiets.edu.pk/admissions"
    },
    {
        "name": "University of Balochistan",
        "city": "Quetta",
        "province": "Balochistan",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Microbiology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://ub.edu.pk/admissions"
    },
    {
        "name": "Mirpur University of Science and Technology (MUST)",
        "city": "Mirpur",
        "province": "Azad Jammu and Kashmir",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://admissions.must.edu.pk"
    },
    {
        "name": "University of Azad Jammu and Kashmir",
        "city": "Muzaffarabad",
        "province": "Azad Jammu and Kashmir",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Health Sciences", "degree": "BS", "level": "Undergraduate"}
        ],
        "link": "https://uajk.edu.pk/admissions"
    },
    {
        "name": "Karakoram International University (KIU)",
        "city": "Gilgit",
        "province": "Gilgit-Baltistan",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Biological Sciences", "degree": "BS", "level": "Undergraduate"},
            {"name": "Information Technology", "degree": "BS IT", "level": "Undergraduate"}
        ],
        "link": "https://kiu.edu.pk/admissions"
    },
    {
        "name": "Information Technology University (ITU)",
        "city": "Lahore",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Artificial Intelligence", "degree": "BS AI", "level": "Undergraduate"}
        ],
        "link": "https://itu.edu.pk/admissions"
    },
    {
        "name": "Rawalpindi Medical University (RMU)",
        "city": "Rawalpindi",
        "province": "Punjab",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Allied Health Sciences", "degree": "BS AHS", "level": "Undergraduate"}
        ],
        "link": "https://rmu.edu.pk/admissions"
    },
    {
        "name": "Pakistan Institute of Engineering and Applied Sciences (PIEAS)",
        "city": "Islamabad",
        "province": "Islamabad Capital Territory",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Electrical Engineering", "degree": "BS EE", "level": "Undergraduate"}
        ],
        "link": "https://pias.ias.gov.pk/admissions"
    },
    {
        "name": "Mehran University of Engineering and Technology",
        "city": "Jamshoro",
        "province": "Sindh",
        "programs": [
            {"name": "Software Engineering", "degree": "BE SE", "level": "Undergraduate"},
            {"name": "Computer Systems", "degree": "BE", "level": "Undergraduate"},
            {"name": "Biomedical Engineering", "degree": "BE", "level": "Undergraduate"}
        ],
        "link": "https://muet.edu.pk/admissions"
    },
    {
        "name": "University of Agriculture Faisalabad (UAF)",
        "city": "Faisalabad",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Biotechnology", "degree": "BS", "level": "Undergraduate"},
            {"name": "Food Science and Technology", "degree": "BS FST", "level": "Undergraduate"},
            {"name": "Veterinary Science", "degree": "BVSc", "level": "Undergraduate"},
            {"name": "Agronomy", "degree": "BS Agronomy", "level": "Undergraduate"}
        ],
        "link": "https://admissions.uaf.edu.pk"
    },
    {
        "name": "Government College University Faisalabad (GCUF)",
        "city": "Faisalabad",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "Software Engineering", "degree": "BS SE", "level": "Undergraduate"},
            {"name": "Mathematics", "degree": "BS Math", "level": "Undergraduate"},
            {"name": "Physics", "degree": "BS Physics", "level": "Undergraduate"},
            {"name": "Chemistry", "degree": "BS Chemistry", "level": "Undergraduate"},
            {"name": "Statistics", "degree": "BS Statistics", "level": "Undergraduate"}
        ],
        "link": "https://gcuf.edu.pk/admissions/"
    },
    {
        "name": "National Textile University (NTU)",
        "city": "Faisalabad",
        "province": "Punjab",
        "programs": [
            {"name": "Textile Engineering", "degree": "BS TE", "level": "Undergraduate"},
            {"name": "Polymer Science and Technology", "degree": "BS PST", "level": "Undergraduate"},
            {"name": "Fabric and Apparel Technology", "degree": "BS FAT", "level": "Undergraduate"},
            {"name": "Chemical Engineering", "degree": "BS ChemE", "level": "Undergraduate"},
            {"name": "Materials Science", "degree": "BS MS", "level": "Undergraduate"}
        ],
        "link": "https://admissions.ntu.edu.pk"
    },
    {
        "name": "Faisalabad Medical University (FMU)",
        "city": "Faisalabad",
        "province": "Punjab",
        "programs": [
            {"name": "Medicine", "degree": "MBBS", "level": "Undergraduate"},
            {"name": "Dental Surgery", "degree": "BDS", "level": "Undergraduate"},
            {"name": "Nursing", "degree": "BS Nursing", "level": "Undergraduate"},
            {"name": "Pharmacy", "degree": "Pharm-D", "level": "Undergraduate"},
            {"name": "Allied Health Sciences", "degree": "BS AHS", "level": "Undergraduate"}
        ],
        "link": "https://pmc.edu.pk"
    },
    {
        "name": "Government College University (Islamia Campus)",
        "city": "Faisalabad",
        "province": "Punjab",
        "programs": [
            {"name": "Computer Science", "degree": "BS CS", "level": "Undergraduate"},
            {"name": "English Literature", "degree": "BS English", "level": "Undergraduate"},
            {"name": "Pakistan Studies", "degree": "BS Pakistan Studies", "level": "Undergraduate"},
            {"name": "Economics", "degree": "BS Economics", "level": "Undergraduate"}
        ],
        "link": "https://gcuf.edu.pk"
    }
]

# Program categories for matching with assessment results
PROGRAM_CATEGORIES = {
    "Computer Science": ["CS", "Computer Science", "Software Engineering", "Artificial Intelligence", "Data Science", "IT", "Cybersecurity"],
    "Medical": ["MBBS", "Medicine", "Dentistry", "BDS", "Pharmacy", "Pharm-D", "Nursing", "Health Sciences", "Physiotherapy", "DPT"],
    "Engineering": ["Engineering", "Computer Engineering", "Electrical Engineering", "Biomedical Engineering"],
    "Sciences": ["Biochemistry", "Biotechnology", "Bioinformatics", "Microbiology", "Biological Sciences"]
}

# Career program keyword mapping for matching with assessment results
CAREER_PROGRAM_KEYWORDS = {
    "Computer and Technology": [
        "Computer Science", "Software Engineering", "Artificial Intelligence",
        "Data Science", "Information Technology", "Computer Engineering", "CS", "IT"
    ],
    "Medical and Healthcare": [
        "MBBS", "Medicine", "Dentistry", "BDS", "Pharm-D", "Pharmacy",
        "Nursing", "DPT", "Physiotherapy", "Health Sciences"
    ],
    "Interdisciplinary": [
        "Biomedical Engineering", "Bioinformatics", "Biotechnology", "Biochemistry"
    ]
}

# Program name aliases for standard categorization
PROGRAM_ALIASES = {
    "BS Computer Science": "Computer Science",
    "BS Software Engineering": "Computer Science",
    "BS Artificial Intelligence": "Computer Science",
    "BS Data Science": "Computer Science",
    "BS Information Technology": "Computer Science",
    "BS CS": "Computer Science",
    "BS SE": "Computer Science",
    "BS AI": "Computer Science",
    "BS DS": "Computer Science",
    "MBBS": "Medical",
    "BDS": "Medical",
    "Pharm-D": "Medical",
    "BS Nursing": "Medical",
    "DPT": "Medical",
    "Biomedical Engineering": "Interdisciplinary",
    "Bioinformatics": "Interdisciplinary"
}

# Markers for data that requires verification
VERIFICATION_NOTES = [
    "Tuition fees vary by program and academic year - verify directly with university official admissions offices",
    "Admission entry tests (MDCAT for Medical, ECAT/NTS/HEC for Engineering & Computing) criteria change annually",
    "Program accreditation status must be confirmed with the Higher Education Commission (HEC) of Pakistan and respective councils (PMDC, NCEAC, PEC)",
    "Campus facilities, regional quotas, and seat distribution are updated during annual admissions cycles",
    "Degree titles and program offerings correspond to active undergraduate faculties as per HEC recognized universities list"
]
