const SITES = [
 {
  "key": "usaid-www",
  "name": "USAID.gov as of January 19, 2025",
  "what": "the text of its pages, PDFs and documents",
  "home": "/usaid-www/",
  "own": "/usaid-www/search?q={q}",
  "json": "/usaid-www/search.json"
 },
 {
  "key": "usaid-archives",
  "name": "USAID’s 2012–2017 and 2017–2020 websites",
  "what": "the text of their pages, PDFs and documents",
  "home": "/usaid-archives/",
  "own": "/usaid-archives/search?q={q}",
  "json": "/usaid-archives/search.json"
 },
 {
  "key": "neglecteddiseases",
  "name": "NeglectedDiseases.gov",
  "what": "the text of its pages",
  "home": "/neglecteddiseases/",
  "own": "/neglecteddiseases/search/?q={q}",
  "pagefind": "/neglecteddiseases/pagefind/pagefind.js"
 },
 {
  "key": "feedthefuture",
  "name": "FeedTheFuture.gov",
  "what": "the text of its pages",
  "home": "/feedthefuture/",
  "own": "/feedthefuture/search/?q={q}",
  "pagefind": "/feedthefuture/pagefind/pagefind.js"
 },
 {
  "key": "usaid-blog",
  "name": "USAID Impact blog",
  "what": "the text of its 2,488 posts, 2010 to 2018",
  "home": "/usaid-blog/",
  "own": "/usaid-blog/search/?q={q}",
  "pagefind": "/usaid-blog/pagefind/pagefind.js"
 },
 {
  "key": "usaid-stories",
  "name": "USAID Stories",
  "what": "the text of its 59 photo and video stories",
  "home": "/usaid-stories/",
  "own": "/usaid-stories/search/?q={q}",
  "pagefind": "/usaid-stories/pagefind/pagefind.js"
 },
 {
  "key": "pmi",
  "name": "PMI.gov",
  "what": "the text of its pages and stories and the titles of its documents",
  "home": "/pmi/",
  "own": "/pmi/search/?q={q}",
  "pagefind": "/pmi/pagefind/pagefind.js"
 },
 {
  "key": "workwithusaid",
  "name": "WorkwithUSAID.gov",
  "what": "the text of its pages, FAQs and partner profiles",
  "home": "/workwithusaid/",
  "own": "/workwithusaid/_archive/search/?q={q}",
  "pagefind": "/workwithusaid/pagefind/pagefind.js"
 },
 {
  "key": "prosperafrica",
  "name": "ProsperAfrica.gov",
  "what": "the text of its pages",
  "home": "/prosperafrica/",
  "own": "/prosperafrica/_archive/search/?q={q}",
  "pagefind": "/prosperafrica/pagefind/pagefind.js"
 },
 {
  "key": "childreninadversity",
  "name": "ChildrenInAdversity.gov",
  "what": "the text of its pages, both editions",
  "home": "/childreninadversity/",
  "own": "/childreninadversity/_archive/search/?q={q}",
  "pagefind": "/childreninadversity/pagefind/pagefind.js"
 },
 {
  "key": "transition",
  "name": "USAID’s previous website",
  "what": "the text of its pages",
  "home": "/transition/",
  "own": "/transition/_archive/search/?q={q}",
  "pagefind": "/transition/pagefind/pagefind.js"
 },
 {
  "key": "usaidlearninglab",
  "name": "USAID Learning Lab",
  "what": "the text of its pages",
  "home": "/usaidlearninglab/",
  "own": "/usaidlearninglab/_archive/search/?q={q}",
  "pagefind": "/usaidlearninglab/pagefind/pagefind.js"
 },
 {
  "key": "edu-links",
  "name": "EducationLinks",
  "what": "the text of its pages",
  "home": "/edu-links/",
  "own": "/edu-links/_archive/search/?q={q}",
  "pagefind": "/edu-links/pagefind/pagefind.js"
 },
 {
  "key": "land-links",
  "name": "LandLinks",
  "what": "the text of its pages",
  "home": "/land-links/",
  "own": "/land-links/_archive/search/?q={q}",
  "pagefind": "/land-links/pagefind/pagefind.js"
 },
 {
  "key": "resiliencelinks",
  "name": "ResilienceLinks",
  "what": "the text of its pages",
  "home": "/resiliencelinks/",
  "own": "/resiliencelinks/_archive/search/?q={q}",
  "pagefind": "/resiliencelinks/pagefind/pagefind.js"
 },
 {
  "key": "agrilinks",
  "name": "Agrilinks",
  "what": "the text of its pages",
  "home": "/agrilinks/",
  "own": "/agrilinks/_archive/search/?q={q}",
  "pagefind": "/agrilinks/pagefind/pagefind.js"
 },
 {
  "key": "biodiversitylinks",
  "name": "BiodiversityLinks",
  "what": "the text of its pages",
  "home": "/biodiversitylinks/",
  "own": "/biodiversitylinks/_archive/search/?q={q}",
  "pagefind": "/biodiversitylinks/pagefind/pagefind.js"
 },
 {
  "key": "climatelinks",
  "name": "Climatelinks",
  "what": "the text of its pages",
  "home": "/climatelinks/",
  "own": "/climatelinks/_archive/search/?q={q}",
  "pagefind": "/climatelinks/pagefind/pagefind.js"
 },
 {
  "key": "drglinks",
  "name": "DRGLinks",
  "what": "the text of its pages",
  "home": "/drglinks/",
  "own": "/drglinks/_archive/search/?q={q}",
  "pagefind": "/drglinks/pagefind/pagefind.js"
 },
 {
  "key": "genderlinks",
  "name": "GenderLinks",
  "what": "the text of its pages",
  "home": "/genderlinks/",
  "own": "/genderlinks/_archive/search/?q={q}",
  "pagefind": "/genderlinks/pagefind/pagefind.js"
 },
 {
  "key": "globalwaters",
  "name": "Globalwaters.org",
  "what": "the text of its pages",
  "home": "/globalwaters/",
  "own": "/globalwaters/_archive/search/?q={q}",
  "pagefind": "/globalwaters/pagefind/pagefind.js"
 },
 {
  "key": "healthmarketlinks",
  "name": "HealthMarketLinks",
  "what": "the text of its pages",
  "home": "/healthmarketlinks/",
  "own": "/healthmarketlinks/_archive/search/?q={q}",
  "pagefind": "/healthmarketlinks/pagefind/pagefind.js"
 },
 {
  "key": "marketlinks",
  "name": "Marketlinks",
  "what": "the text of its pages",
  "home": "/marketlinks/",
  "own": "/marketlinks/_archive/search/?q={q}",
  "pagefind": "/marketlinks/pagefind/pagefind.js"
 },
 {
  "key": "advancingnutrition",
  "name": "USAID Advancing Nutrition",
  "what": "the text of its pages",
  "home": "/advancingnutrition/",
  "own": "/advancingnutrition/_archive/search/?q={q}",
  "pagefind": "/advancingnutrition/pagefind/pagefind.js"
 },
 {
  "key": "allchildrenreading",
  "name": "All Children Reading",
  "what": "the text of its pages",
  "home": "/allchildrenreading/",
  "own": "/allchildrenreading/_archive/search/?q={q}",
  "pagefind": "/allchildrenreading/pagefind/pagefind.js"
 },
 {
  "key": "fsnnetwork",
  "name": "FSN Network",
  "what": "the text of its pages",
  "home": "/fsnnetwork/",
  "own": "/fsnnetwork/_archive/search/?q={q}",
  "pagefind": "/fsnnetwork/pagefind/pagefind.js"
 },
 {
  "key": "healthpolicyplus",
  "name": "Health Policy Plus",
  "what": "the text of its pages",
  "home": "/healthpolicyplus/",
  "own": "/healthpolicyplus/_archive/search/?q={q}",
  "pagefind": "/healthpolicyplus/pagefind/pagefind.js"
 },
 {
  "key": "k4health",
  "name": "K4Health",
  "what": "the text of its pages",
  "home": "/k4health/",
  "own": "/k4health/_archive/search/?q={q}",
  "pagefind": "/k4health/pagefind/pagefind.js"
 },
 {
  "key": "spring-nutrition",
  "name": "SPRING",
  "what": "the text of its pages",
  "home": "/spring-nutrition/",
  "own": "/spring-nutrition/_archive/search/?q={q}",
  "pagefind": "/spring-nutrition/pagefind/pagefind.js"
 },
 {
  "key": "usaidgems",
  "name": "USAID GEMS",
  "what": "the text of its pages",
  "home": "/usaidgems/",
  "own": "/usaidgems/_archive/search/?q={q}",
  "pagefind": "/usaidgems/pagefind/pagefind.js"
 },
 {
  "key": "urban-links",
  "name": "Urban Links",
  "what": "the text of its pages",
  "home": "/urban-links/",
  "own": "/urban-links/_archive/search/?q={q}",
  "pagefind": "/urban-links/pagefind/pagefind.js"
 },
 {
  "key": "rmportal",
  "name": "RMPortal",
  "what": "the text of its pages",
  "home": "/rmportal/",
  "own": "/rmportal/_archive/search/?q={q}",
  "pagefind": "/rmportal/pagefind/pagefind.js"
 },
 {
  "key": "igwg",
  "name": "Interagency Gender Working Group",
  "what": "the text of its pages",
  "home": "/igwg/",
  "own": "/igwg/_archive/search/?q={q}",
  "pagefind": "/igwg/pagefind/pagefind.js"
 },
 {
  "key": "mcsprogram",
  "name": "Maternal and Child Survival Program",
  "what": "the text of its pages",
  "home": "/mcsprogram/",
  "own": "/mcsprogram/_archive/search/?q={q}",
  "pagefind": "/mcsprogram/pagefind/pagefind.js"
 },
 {
  "key": "advancingpartners",
  "name": "Advancing Partners & Communities",
  "what": "the text of its pages",
  "home": "/advancingpartners/",
  "own": "/advancingpartners/_archive/search/?q={q}",
  "pagefind": "/advancingpartners/pagefind/pagefind.js"
 },
 {
  "key": "nutritioninnovationlab",
  "name": "Nutrition Innovation Lab",
  "what": "the text of its pages",
  "home": "/nutritioninnovationlab/",
  "own": "/nutritioninnovationlab/_archive/search/?q={q}",
  "pagefind": "/nutritioninnovationlab/pagefind/pagefind.js"
 },
 {
  "key": "hciproject",
  "name": "Health Care Improvement Portal",
  "what": "the text of its pages",
  "home": "/hciproject/",
  "own": "/hciproject/_archive/search/?q={q}",
  "pagefind": "/hciproject/pagefind/pagefind.js"
 },
 {
  "key": "encapafrica",
  "name": "ENCAP Africa",
  "what": "the text of its pages",
  "home": "/encapafrica/",
  "own": "/encapafrica/_archive/search/?q={q}",
  "pagefind": "/encapafrica/pagefind/pagefind.js"
 },
 {
  "key": "frameweb",
  "name": "FRAMEweb",
  "what": "the text of its pages",
  "home": "/frameweb/",
  "own": "/frameweb/_archive/search/?q={q}",
  "pagefind": "/frameweb/pagefind/pagefind.js"
 },
 {
  "key": "egateg",
  "name": "USAID Economic Growth",
  "what": "the text of its pages",
  "home": "/egateg/",
  "own": "/egateg/_archive/search/?q={q}",
  "pagefind": "/egateg/pagefind/pagefind.js"
 },
 {
  "key": "microlinks",
  "name": "microLINKS",
  "what": "the text of its pages",
  "home": "/microlinks/",
  "own": "/microlinks/_archive/search/?q={q}",
  "pagefind": "/microlinks/pagefind/pagefind.js"
 },
 {
  "key": "e2aproject",
  "name": "E2A: Evidence to Action",
  "what": "the text of its pages",
  "home": "/e2aproject/",
  "own": "/e2aproject/_archive/search/?q={q}",
  "pagefind": "/e2aproject/pagefind/pagefind.js"
 },
 {
  "key": "leafasia",
  "name": "USAID LEAF",
  "what": "the text of its pages",
  "home": "/leafasia/",
  "own": "/leafasia/_archive/search/?q={q}",
  "pagefind": "/leafasia/pagefind/pagefind.js"
 },
 {
  "key": "usaidrdw",
  "name": "USAID Wildlife Asia",
  "what": "the text of its pages",
  "home": "/usaidrdw/",
  "own": "/usaidrdw/_archive/search/?q={q}",
  "pagefind": "/usaidrdw/pagefind/pagefind.js"
 },
 {
  "key": "phrplus",
  "name": "PHRplus",
  "what": "the text of its pages",
  "home": "/phrplus/",
  "own": "/phrplus/_archive/search/?q={q}",
  "pagefind": "/phrplus/pagefind/pagefind.js"
 },
 {
  "key": "postabortioncare",
  "name": "Postabortion Care",
  "what": "the text of its pages",
  "home": "/postabortioncare/",
  "own": "/postabortioncare/_archive/search/?q={q}",
  "pagefind": "/postabortioncare/pagefind/pagefind.js"
 },
 {
  "key": "africairs",
  "name": "Africa Indoor Residual Spraying",
  "what": "the text of its pages",
  "home": "/africairs/",
  "own": "/africairs/_archive/search/?q={q}",
  "pagefind": "/africairs/pagefind/pagefind.js"
 },
 {
  "key": "rtachesn",
  "name": "Research Technical Assistance Center",
  "what": "the text of its pages",
  "home": "/rtachesn/",
  "own": "/rtachesn/_archive/search/?q={q}",
  "pagefind": "/rtachesn/pagefind/pagefind.js"
 },
 {
  "key": "satradehub",
  "name": "Southern Africa Trade Hub",
  "what": "the text of its pages",
  "home": "/satradehub/",
  "own": "/satradehub/_archive/search/?q={q}",
  "pagefind": "/satradehub/pagefind/pagefind.js"
 },
 {
  "key": "policyproject",
  "name": "The POLICY Project",
  "what": "the text of its pages",
  "home": "/policyproject/",
  "own": "/policyproject/_archive/search/?q={q}",
  "pagefind": "/policyproject/pagefind/pagefind.js"
 },
 {
  "key": "eatradehub",
  "name": "East Africa Trade and Investment Hub",
  "what": "the text of its pages",
  "home": "/eatradehub/",
  "own": "/eatradehub/_archive/search/?q={q}",
  "pagefind": "/eatradehub/pagefind/pagefind.js"
 },
 {
  "key": "ehproject",
  "name": "Environmental Health Project",
  "what": "the text of its pages",
  "home": "/ehproject/",
  "own": "/ehproject/_archive/search/?q={q}",
  "pagefind": "/ehproject/pagefind/pagefind.js"
 },
 {
  "key": "usaidlandtenure",
  "name": "Land Tenure and Property Rights Portal",
  "what": "the text of its pages",
  "home": "/usaidlandtenure/",
  "own": "/usaidlandtenure/_archive/search/?q={q}",
  "pagefind": "/usaidlandtenure/pagefind/pagefind.js"
 },
 {
  "key": "actntdswest",
  "name": "Act to End NTDs | West",
  "what": "the text of its pages",
  "home": "/actntdswest/",
  "own": "/actntdswest/_archive/search/?q={q}",
  "pagefind": "/actntdswest/pagefind/pagefind.js"
 },
 {
  "key": "c-changeprogram",
  "name": "C-Change",
  "what": "the text of its pages",
  "home": "/c-changeprogram/",
  "own": "/c-changeprogram/_archive/search/?q={q}",
  "pagefind": "/c-changeprogram/pagefind/pagefind.js"
 },
 {
  "key": "qaproject",
  "name": "Quality Assurance Project",
  "what": "the text of its pages",
  "home": "/qaproject/",
  "own": "/qaproject/_archive/search/?q={q}",
  "pagefind": "/qaproject/pagefind/pagefind.js"
 },
 {
  "key": "pvo",
  "name": "U.S. PVO Registry",
  "what": "the text of its pages",
  "home": "/pvo/",
  "own": "/pvo/_archive/search/?q={q}",
  "pagefind": "/pvo/pagefind/pagefind.js"
 },
 {
  "key": "trainethelp",
  "name": "TraiNet Help",
  "what": "the text of its pages",
  "home": "/trainethelp/",
  "own": "/trainethelp/_archive/search/?q={q}",
  "pagefind": "/trainethelp/pagefind/pagefind.js"
 },
 {
  "key": "africastories",
  "name": "USAID in Africa: Success Stories",
  "what": "the text of its pages",
  "home": "/africastories/",
  "own": "/africastories/_archive/search/?q={q}",
  "pagefind": "/africastories/pagefind/pagefind.js"
 },
 {
  "key": "africaphotos",
  "name": "USAID in Africa: Photo Library",
  "what": "the text of its pages",
  "home": "/africaphotos/",
  "own": "/africaphotos/_archive/search/?q={q}",
  "pagefind": "/africaphotos/pagefind/pagefind.js"
 },
 {
  "key": "ict",
  "name": "ICT@USAID",
  "what": "the text of its pages",
  "home": "/ict/",
  "own": "/ict/_archive/search/?q={q}",
  "pagefind": "/ict/pagefind/pagefind.js"
 },
 {
  "key": "forward",
  "name": "USAID Forward",
  "what": "the text of its pages",
  "home": "/forward/",
  "own": "/forward/_archive/search/?q={q}",
  "pagefind": "/forward/pagefind/pagefind.js"
 },
 {
  "key": "50th",
  "name": "USAID’s 50th Anniversary",
  "what": "the text of its pages",
  "home": "/50th/",
  "own": "/50th/_archive/search/?q={q}",
  "pagefind": "/50th/pagefind/pagefind.js"
 },
 {
  "key": "hurricane",
  "name": "USAID Hurricane Relief",
  "what": "the text of its pages",
  "home": "/hurricane/",
  "own": "/hurricane/_archive/search/?q={q}",
  "pagefind": "/hurricane/pagefind/pagefind.js"
 },
 {
  "key": "ghiqc",
  "name": "USAID Global Health IQCs",
  "what": "the text of its pages",
  "home": "/ghiqc/",
  "own": "/ghiqc/_archive/search/?q={q}",
  "pagefind": "/ghiqc/pagefind/pagefind.js"
 },
 {
  "key": "5thbday",
  "name": "Every Child Deserves a 5th Birthday",
  "what": "the text of its pages",
  "home": "/5thbday/",
  "own": "/5thbday/_archive/search/?q={q}",
  "pagefind": "/5thbday/pagefind/pagefind.js"
 },
 {
  "key": "africanstrategies4health",
  "name": "African Strategies for Health",
  "what": "the text of its pages",
  "home": "/africanstrategies4health/",
  "own": "/africanstrategies4health/_archive/search/?q={q}",
  "pagefind": "/africanstrategies4health/pagefind/pagefind.js"
 },
 {
  "key": "stoppingassuccess",
  "name": "Stopping As Success",
  "what": "the text of its pages",
  "home": "/stoppingassuccess/",
  "own": "/stoppingassuccess/_archive/search/?q={q}",
  "pagefind": "/stoppingassuccess/pagefind/pagefind.js"
 },
 {
  "key": "swpwater",
  "name": "Sustainable Water Partnership",
  "what": "the text of its pages",
  "home": "/swpwater/",
  "own": "/swpwater/_archive/search/?q={q}",
  "pagefind": "/swpwater/pagefind/pagefind.js"
 },
 {
  "key": "usaidlea",
  "name": "Leer y Aprender",
  "what": "the text of its pages",
  "home": "/usaidlea/",
  "own": "/usaidlea/_archive/search/?q={q}",
  "pagefind": "/usaidlea/pagefind/pagefind.js"
 },
 {
  "key": "ccmcentral",
  "name": "CCM Central",
  "what": "the text of its pages",
  "home": "/ccmcentral/",
  "own": "/ccmcentral/_archive/search/?q={q}",
  "pagefind": "/ccmcentral/pagefind/pagefind.js"
 },
 {
  "key": "albania",
  "name": "USAID/Albania",
  "what": "the text of its pages",
  "home": "/albania/",
  "own": "/albania/_archive/search/?q={q}",
  "pagefind": "/albania/pagefind/pagefind.js"
 },
 {
  "key": "ukraine",
  "name": "USAID/Ukraine",
  "what": "the text of its pages",
  "home": "/ukraine/",
  "own": "/ukraine/_archive/search/?q={q}",
  "pagefind": "/ukraine/pagefind/pagefind.js"
 },
 {
  "key": "georgia",
  "name": "USAID/Georgia",
  "what": "the text of its pages",
  "home": "/georgia/",
  "own": "/georgia/_archive/search/?q={q}",
  "pagefind": "/georgia/pagefind/pagefind.js"
 },
 {
  "key": "moldova",
  "name": "USAID/Moldova",
  "what": "the text of its pages",
  "home": "/moldova/",
  "own": "/moldova/_archive/search/?q={q}",
  "pagefind": "/moldova/pagefind/pagefind.js"
 },
 {
  "key": "kenya",
  "name": "USAID/Kenya",
  "what": "the text of its pages",
  "home": "/kenya/",
  "own": "/kenya/_archive/search/?q={q}",
  "pagefind": "/kenya/pagefind/pagefind.js"
 },
 {
  "key": "sa",
  "name": "USAID/Southern Africa",
  "what": "the text of its pages",
  "home": "/sa/",
  "own": "/sa/_archive/search/?q={q}",
  "pagefind": "/sa/pagefind/pagefind.js"
 },
 {
  "key": "haiti",
  "name": "USAID/Haiti",
  "what": "the text of its pages",
  "home": "/haiti/",
  "own": "/haiti/_archive/search/?q={q}",
  "pagefind": "/haiti/pagefind/pagefind.js"
 },
 {
  "key": "philippines",
  "name": "USAID/Philippines",
  "what": "the text of its pages",
  "home": "/philippines/",
  "own": "/philippines/_archive/search/?q={q}",
  "pagefind": "/philippines/pagefind/pagefind.js"
 },
 {
  "key": "afghanistan",
  "name": "USAID/Afghanistan",
  "what": "the text of its pages",
  "home": "/afghanistan/",
  "own": "/afghanistan/_archive/search/?q={q}",
  "pagefind": "/afghanistan/pagefind/pagefind.js"
 },
 {
  "key": "belarus",
  "name": "USAID/Belarus",
  "what": "the text of its pages",
  "home": "/belarus/",
  "own": "/belarus/_archive/search/?q={q}",
  "pagefind": "/belarus/pagefind/pagefind.js"
 },
 {
  "key": "partnerships",
  "name": "USAID Global Partnerships",
  "what": "the text of its pages",
  "home": "/partnerships/",
  "own": "/partnerships/_archive/search/?q={q}",
  "pagefind": "/partnerships/pagefind/pagefind.js"
 },
 {
  "key": "aidsfree",
  "name": "AIDSFree",
  "what": "the text of its pages",
  "home": "/aidsfree/",
  "own": "/aidsfree/_archive/search/?q={q}",
  "pagefind": "/aidsfree/pagefind/pagefind.js"
 },
 {
  "key": "procurement",
  "name": "USAID Procurement",
  "what": "the text of its pages",
  "home": "/procurement/",
  "own": "/procurement/_archive/search/?q={q}",
  "pagefind": "/procurement/pagefind/pagefind.js"
 },
 {
  "key": "senegal",
  "name": "USAID/Senegal",
  "what": "the text of its pages",
  "home": "/senegal/",
  "own": "/senegal/_archive/search/?q={q}",
  "pagefind": "/senegal/pagefind/pagefind.js"
 },
 {
  "key": "centralasia",
  "name": "USAID/Central Asia",
  "what": "the text of its pages",
  "home": "/centralasia/",
  "own": "/centralasia/_archive/search/?q={q}",
  "pagefind": "/centralasia/pagefind/pagefind.js"
 },
 {
  "key": "russia",
  "name": "USAID/Russia",
  "what": "the text of its pages",
  "home": "/russia/",
  "own": "/russia/_archive/search/?q={q}",
  "pagefind": "/russia/pagefind/pagefind.js"
 },
 {
  "key": "indonesia",
  "name": "USAID/Indonesia",
  "what": "the text of its pages",
  "home": "/indonesia/",
  "own": "/indonesia/_archive/search/?q={q}",
  "pagefind": "/indonesia/pagefind/pagefind.js"
 },
 {
  "key": "romania",
  "name": "USAID/Romania",
  "what": "the text of its pages",
  "home": "/romania/",
  "own": "/romania/_archive/search/?q={q}",
  "pagefind": "/romania/pagefind/pagefind.js"
 },
 {
  "key": "brazil",
  "name": "USAID/Brazil",
  "what": "the text of its pages",
  "home": "/brazil/",
  "own": "/brazil/_archive/search/?q={q}",
  "pagefind": "/brazil/pagefind/pagefind.js"
 },
 {
  "key": "timor-leste",
  "name": "USAID/Timor-Leste",
  "what": "the text of its pages",
  "home": "/timor-leste/",
  "own": "/timor-leste/_archive/search/?q={q}",
  "pagefind": "/timor-leste/pagefind/pagefind.js"
 },
 {
  "key": "bulgaria",
  "name": "USAID/Bulgaria",
  "what": "the text of its pages",
  "home": "/bulgaria/",
  "own": "/bulgaria/_archive/search/?q={q}",
  "pagefind": "/bulgaria/pagefind/pagefind.js"
 },
 {
  "key": "colombia",
  "name": "USAID/Colombia",
  "what": "the text of its pages",
  "home": "/colombia/",
  "own": "/colombia/_archive/search/?q={q}",
  "pagefind": "/colombia/pagefind/pagefind.js"
 },
 {
  "key": "armenia",
  "name": "USAID/Armenia",
  "what": "the text of its pages",
  "home": "/armenia/",
  "own": "/armenia/_archive/search/?q={q}",
  "pagefind": "/armenia/pagefind/pagefind.js"
 },
 {
  "key": "vietnam",
  "name": "USAID/Vietnam",
  "what": "the text of its pages",
  "home": "/vietnam/",
  "own": "/vietnam/_archive/search/?q={q}",
  "pagefind": "/vietnam/pagefind/pagefind.js"
 },
 {
  "key": "eastafrica",
  "name": "USAID/East Africa",
  "what": "the text of its pages",
  "home": "/eastafrica/",
  "own": "/eastafrica/_archive/search/?q={q}",
  "pagefind": "/eastafrica/pagefind/pagefind.js"
 },
 {
  "key": "ethiopia",
  "name": "USAID/Ethiopia",
  "what": "the text of its pages",
  "home": "/ethiopia/",
  "own": "/ethiopia/_archive/search/?q={q}",
  "pagefind": "/ethiopia/pagefind/pagefind.js"
 },
 {
  "key": "mongolia",
  "name": "USAID/Mongolia",
  "what": "the text of its pages",
  "home": "/mongolia/",
  "own": "/mongolia/_archive/search/?q={q}",
  "pagefind": "/mongolia/pagefind/pagefind.js"
 },
 {
  "key": "nicaragua",
  "name": "USAID/Nicaragua",
  "what": "the text of its pages",
  "home": "/nicaragua/",
  "own": "/nicaragua/_archive/search/?q={q}",
  "pagefind": "/nicaragua/pagefind/pagefind.js"
 },
 {
  "key": "iraq",
  "name": "USAID/Iraq",
  "what": "the text of its pages",
  "home": "/iraq/",
  "own": "/iraq/_archive/search/?q={q}",
  "pagefind": "/iraq/pagefind/pagefind.js"
 },
 {
  "key": "paraguay",
  "name": "USAID/Paraguay",
  "what": "the text of its pages",
  "home": "/paraguay/",
  "own": "/paraguay/_archive/search/?q={q}",
  "pagefind": "/paraguay/pagefind/pagefind.js"
 },
 {
  "key": "ecuador",
  "name": "USAID/Ecuador",
  "what": "the text of its pages",
  "home": "/ecuador/",
  "own": "/ecuador/_archive/search/?q={q}",
  "pagefind": "/ecuador/pagefind/pagefind.js"
 },
 {
  "key": "nigeria",
  "name": "USAID/Nigeria",
  "what": "the text of its pages",
  "home": "/nigeria/",
  "own": "/nigeria/_archive/search/?q={q}",
  "pagefind": "/nigeria/pagefind/pagefind.js"
 },
 {
  "key": "serbia",
  "name": "USAID/Serbia and Montenegro",
  "what": "the text of its pages",
  "home": "/serbia/",
  "own": "/serbia/_archive/search/?q={q}",
  "pagefind": "/serbia/pagefind/pagefind.js"
 },
 {
  "key": "cambodia",
  "name": "USAID/Cambodia",
  "what": "the text of its pages",
  "home": "/cambodia/",
  "own": "/cambodia/_archive/search/?q={q}",
  "pagefind": "/cambodia/pagefind/pagefind.js"
 },
 {
  "key": "liberia",
  "name": "USAID/Liberia",
  "what": "the text of its pages",
  "home": "/liberia/",
  "own": "/liberia/_archive/search/?q={q}",
  "pagefind": "/liberia/pagefind/pagefind.js"
 },
 {
  "key": "azerbaijan",
  "name": "USAID/Azerbaijan",
  "what": "the text of its pages",
  "home": "/azerbaijan/",
  "own": "/azerbaijan/_archive/search/?q={q}",
  "pagefind": "/azerbaijan/pagefind/pagefind.js"
 },
 {
  "key": "jordan",
  "name": "USAID/Jordan",
  "what": "the text of its pages",
  "home": "/jordan/",
  "own": "/jordan/_archive/search/?q={q}",
  "pagefind": "/jordan/pagefind/pagefind.js"
 },
 {
  "key": "jamaica",
  "name": "USAID/Jamaica",
  "what": "the text of its pages",
  "home": "/jamaica/",
  "own": "/jamaica/_archive/search/?q={q}",
  "pagefind": "/jamaica/pagefind/pagefind.js"
 },
 {
  "key": "srilanka",
  "name": "USAID/Sri Lanka",
  "what": "the text of its pages",
  "home": "/srilanka/",
  "own": "/srilanka/_archive/search/?q={q}",
  "pagefind": "/srilanka/pagefind/pagefind.js"
 },
 {
  "key": "bolivia",
  "name": "USAID/Bolivia",
  "what": "the text of its pages",
  "home": "/bolivia/",
  "own": "/bolivia/_archive/search/?q={q}",
  "pagefind": "/bolivia/pagefind/pagefind.js"
 },
 {
  "key": "madagascar",
  "name": "USAID/Madagascar",
  "what": "the text of its pages",
  "home": "/madagascar/",
  "own": "/madagascar/_archive/search/?q={q}",
  "pagefind": "/madagascar/pagefind/pagefind.js"
 },
 {
  "key": "peru",
  "name": "USAID/Peru",
  "what": "the text of its pages",
  "home": "/peru/",
  "own": "/peru/_archive/search/?q={q}",
  "pagefind": "/peru/pagefind/pagefind.js"
 },
 {
  "key": "mali",
  "name": "USAID/Mali",
  "what": "the text of its pages",
  "home": "/mali/",
  "own": "/mali/_archive/search/?q={q}",
  "pagefind": "/mali/pagefind/pagefind.js"
 },
 {
  "key": "bosnia",
  "name": "USAID/Bosnia and Herzegovina",
  "what": "the text of its pages",
  "home": "/bosnia/",
  "own": "/bosnia/_archive/search/?q={q}",
  "pagefind": "/bosnia/pagefind/pagefind.js"
 },
 {
  "key": "tanzania",
  "name": "USAID/Tanzania",
  "what": "the text of its pages",
  "home": "/tanzania/",
  "own": "/tanzania/_archive/search/?q={q}",
  "pagefind": "/tanzania/pagefind/pagefind.js"
 },
 {
  "key": "ghana",
  "name": "USAID/Ghana",
  "what": "the text of its pages",
  "home": "/ghana/",
  "own": "/ghana/_archive/search/?q={q}",
  "pagefind": "/ghana/pagefind/pagefind.js"
 },
 {
  "key": "zambia",
  "name": "USAID/Zambia",
  "what": "the text of its pages",
  "home": "/zambia/",
  "own": "/zambia/_archive/search/?q={q}",
  "pagefind": "/zambia/pagefind/pagefind.js"
 },
 {
  "key": "croatia",
  "name": "USAID/Croatia",
  "what": "the text of its pages",
  "home": "/croatia/",
  "own": "/croatia/_archive/search/?q={q}",
  "pagefind": "/croatia/pagefind/pagefind.js"
 },
 {
  "key": "lebanon",
  "name": "USAID/Lebanon",
  "what": "the text of its pages",
  "home": "/lebanon/",
  "own": "/lebanon/_archive/search/?q={q}",
  "pagefind": "/lebanon/pagefind/pagefind.js"
 },
 {
  "key": "uganda",
  "name": "USAID/Uganda",
  "what": "the text of its pages",
  "home": "/uganda/",
  "own": "/uganda/_archive/search/?q={q}",
  "pagefind": "/uganda/pagefind/pagefind.js"
 },
 {
  "key": "rwanda",
  "name": "USAID/Rwanda",
  "what": "the text of its pages",
  "home": "/rwanda/",
  "own": "/rwanda/_archive/search/?q={q}",
  "pagefind": "/rwanda/pagefind/pagefind.js"
 },
 {
  "key": "rcsa",
  "name": "USAID Regional Center for Southern Africa",
  "what": "the text of its pages",
  "home": "/rcsa/",
  "own": "/rcsa/_archive/search/?q={q}",
  "pagefind": "/rcsa/pagefind/pagefind.js"
 },
 {
  "key": "projects-albania",
  "name": "USAID/Albania Projects",
  "what": "the text of its pages",
  "home": "/projects-albania/",
  "own": "/projects-albania/_archive/search/?q={q}",
  "pagefind": "/projects-albania/pagefind/pagefind.js"
 },
 {
  "key": "frontiers",
  "name": "Frontiers in Development",
  "what": "the text of its pages",
  "home": "/frontiers/",
  "own": "/frontiers/_archive/search/?q={q}",
  "pagefind": "/frontiers/pagefind/pagefind.js"
 },
 {
  "key": "macedonia",
  "name": "USAID/Macedonia",
  "what": "the text of its pages",
  "home": "/macedonia/",
  "own": "/macedonia/_archive/search/?q={q}",
  "pagefind": "/macedonia/pagefind/pagefind.js"
 },
 {
  "key": "egypt",
  "name": "USAID/Egypt",
  "what": "the text of its pages",
  "home": "/egypt/",
  "own": "/egypt/_archive/search/?q={q}",
  "pagefind": "/egypt/pagefind/pagefind.js"
 },
 {
  "key": "elsalvador",
  "name": "USAID/El Salvador",
  "what": "the text of its pages",
  "home": "/elsalvador/",
  "own": "/elsalvador/_archive/search/?q={q}",
  "pagefind": "/elsalvador/pagefind/pagefind.js"
 },
 {
  "key": "nepal",
  "name": "USAID/Nepal",
  "what": "the text of its pages",
  "home": "/nepal/",
  "own": "/nepal/_archive/search/?q={q}",
  "pagefind": "/nepal/pagefind/pagefind.js"
 },
 {
  "key": "dec",
  "name": "Document library (Development Experience Clearinghouse)",
  "what": "document titles and document IDs",
  "home": "/dec/",
  "own": "/dec/search?q={q}",
  "json": "/dec/search.json",
  "inside": "/dec/search?in=text&q={q}"
 },
 {
  "key": "ecd",
  "name": "Environmental Compliance Database",
  "what": "review titles and file numbers",
  "home": "/ecd/",
  "own": "/ecd/search?q={q}",
  "json": "/ecd/search.json",
  "inside": "/ecd/search?in=text&q={q}"
 },
 {
  "key": "usaid-ddl",
  "name": "Development Data Library",
  "what": "dataset titles, descriptions, keywords and column names",
  "home": "/usaid-ddl/",
  "own": "/usaid-ddl/datasets?q={q}",
  "json": "/usaid-ddl/search.json"
 },
 {
  "key": "usaid-results",
  "name": "Dollars to Results",
  "what": "country and sector names",
  "home": "/usaid-results/",
  "own": "/usaid-results/countries",
  "json": "/usaid-results/search.json"
 },
 {
  "key": "usaid-roadmaps",
  "name": "Country Roadmaps",
  "what": "country and indicator names",
  "home": "/usaid-roadmaps/",
  "own": "",
  "json": "/usaid-roadmaps/search.json"
 },
 {
  "key": "usaid-idea",
  "name": "IDEA",
  "what": "country names, report titles and indicator names",
  "home": "/usaid-idea/",
  "own": "/usaid-idea/indicators?q={q}",
  "json": "/usaid-idea/search.json"
 },
 {
  "key": "usaid",
  "name": "USAID Website Explorer",
  "what": "titles and addresses of everything saved from usaid.gov and 428 related sites",
  "home": "/usaid/",
  "own": "/usaid/search?q={q}",
  "json": "/usaid/search.json"
 }
];
// Search across all USAID rebuilds. tools/build.py puts `const SITES = [...]` above this text and writes
// public/search/search.js. Each rebuild is asked for its own matches (the count and the first five); nothing is
// indexed here. A rebuild that does not answer is listed with a link to its own search page.
(function () {
  "use strict";
  var form = document.getElementById("find");
  var input = document.getElementById("q");
  var status = document.getElementById("status");
  var out = document.getElementById("results");
  var TIMEOUT = 30000;
  // Each static index loads its own worker and files. Asking all of them at once left a visitor's browser unable to
  // finish most of them in time, so only a few are asked at once.
  var AT_ONCE = 6;
  var waiting = [], busy = 0;

  function next() {
    while (busy < AT_ONCE && waiting.length) {
      busy += 1;
      waiting.shift()();
    }
  }
  // Runs task(signal) when a place is free. Its time limit starts then, not while it waits its turn. A static search
  // index gives no sign when it hangs, so the limit is kept here.
  function queued(task) {
    return new Promise(function (yes, no) {
      waiting.push(function () {
        var ctl = new AbortController(), timer;
        var limit = new Promise(function (_, late) {
          timer = setTimeout(function () { ctl.abort(); late(new Error("timeout")); }, TIMEOUT);
        });
        Promise.race([task(ctl.signal), limit]).then(yes, no).then(function () {
          clearTimeout(timer);
          busy -= 1;
          next();
        });
      });
      next();
    });
  }

  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") n.textContent = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (k) { if (k) n.appendChild(k); });
    return n;
  }
  function num(n) { return n.toLocaleString("en-US"); }
  function plain(htmlText) {
    var d = new DOMParser().parseFromString(String(htmlText || ""), "text/html");
    return (d.body.textContent || "").replace(/\s+/g, " ").trim();
  }
  // An address in a rebuild's answer is used only if it is a path on this site: "/dec/doc/…", never another
  // site's address or a "javascript:" one.
  function sitePath(u) {
    return typeof u === "string" && u.charAt(0) === "/" && u.charAt(1) !== "/" && u.indexOf("\\") === -1 ? u : null;
  }
  function count(r) {
    if (r.total === null || r.total === undefined) return "many matches";
    if (r.capped) return num(r.total) + " or more matches";
    return num(r.total) + (r.total === 1 ? " match" : " matches");
  }

  function askJson(site, q, signal) {
    return fetch(site.json + "?q=" + encodeURIComponent(q), { headers: { Accept: "application/json" }, signal: signal })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      });
  }
  function askPagefind(site, q, attempt) {
    // A browser remembers a module that failed to load, so a second try asks under a new address.
    return import(site.pagefind + (attempt ? "?retry=" + attempt : "")).then(function (pf) {
      return pf.search(q).then(function (s) {
        var hits = (s && s.results) || [];
        return Promise.all(hits.slice(0, 5).map(function (h) { return h.data(); })).then(function (top) {
          return {
            total: hits.length,
            results: top.map(function (d) {
              return { title: (d.meta && d.meta.title) || d.url, url: d.url, note: plain(d.excerpt) };
            })
          };
        });
      });
    });
  }

  function section(site, q, r) {
    var own = site.own ? site.own.replace("{q}", encodeURIComponent(q)) : site.home;
    var list = el("ol", {}, r.results.map(function (x) {
      return el("li", {}, [el("a", { href: x.url, text: String(x.title || x.url) }), x.note ? el("div", { "class": "meta", text: String(x.note) }) : null]);
    }));
    var all = r.total === null || r.total === undefined || r.capped || r.total > r.results.length;
    var more = el("p", { "class": "more" }, [
      el("a", { href: all ? (sitePath(r.more) || own) : site.home, text: (all ? "See all of them in " : "Open ") + site.name + " →" }),
      site.inside ? el("a", { href: site.inside.replace("{q}", encodeURIComponent(q)), text: "Search inside its documents →" }) : null
    ]);
    return el("section", { "class": "hit", "aria-labelledby": "h-" + site.key }, [
      el("h2", { id: "h-" + site.key }, [el("a", { href: site.home, text: site.name }), el("span", { "class": "count", text: count(r) })]),
      el("p", { "class": "what", text: "Searched: " + site.what + "." }),
      list,
      more
    ]);
  }

  function run(q) {
    out.textContent = "";
    if (!q) { status.textContent = ""; return; }
    document.title = q + " · Search · USAID, Rebuilt";
    status.textContent = "Searching " + SITES.length + " rebuilt sites…";
    var slots = SITES.map(function () { var d = el("div"); out.appendChild(d); return d; });
    var empty = [], failed = [], found = 0, done = 0;

    function finish() {
      done += 1;
      if (done < SITES.length) {
        status.textContent = "Searching… " + done + " of " + SITES.length + " rebuilt sites have answered.";
        return;
      }
      status.textContent = found
        ? "Matches in " + found + " of " + SITES.length + " rebuilt sites. Each shows its first five."
        : "No matches in any of the " + SITES.length + " rebuilt sites.";
      function listOf(title, sites, link) {
        if (!sites.length) return null;
        return el("div", { "class": "none" }, [
          el("h2", { text: title }),
          el("ul", {}, sites.map(function (s) {
            var own = s.own ? s.own.replace("{q}", encodeURIComponent(q)) : s.home;
            return el("li", {}, [document.createTextNode(s.name + " (searched: " + s.what + ")" + (link ? ". " : "")),
              link ? el("a", { href: own, text: "Search it directly" }) : null]);
          }))
        ]);
      }
      [listOf("No matches in", empty, false), listOf("Could not be searched just now", failed, true)].forEach(function (n) {
        if (n) out.appendChild(n);
      });
    }

    function ask(site, attempt) {
      return queued(function (signal) {
        return site.pagefind ? askPagefind(site, q, attempt) : askJson(site, q, signal);
      }).catch(function (e) {
        if (attempt) throw e;
        return ask(site, 1);
      });
    }

    SITES.forEach(function (site, i) {
      ask(site, 0).then(function (r) {
        if (r && Array.isArray(r.results)) {
          r.results = r.results.filter(function (x) { return x && sitePath(x.url); });
        }
        if (r && r.results && r.results.length) {
          found += 1;
          slots[i].appendChild(section(site, q, r));
        } else {
          empty.push(site);
        }
      }).catch(function () {
        failed.push(site);
      }).then(finish);
    });
  }

  var q0 = (new URLSearchParams(location.search).get("q") || "").trim();
  input.value = q0;
  run(q0);
  // The form is a plain GET to this page, so a search has its own address and the Back button works.
  form.addEventListener("submit", function (e) {
    var q = input.value.trim();
    if (!q) e.preventDefault();
  });
})();
