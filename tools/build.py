"""USAID, Rebuilt: one page that brings together Wayback Machine Labs' rebuilds of USAID's websites, document
libraries and data dashboards. Writes public/index.html, about.html, search/index.html, search/search.js, 404.html
and sitemap.xml.

The bar that every rebuild shows at the top of its pages is shared/rebuilt_strip.py; tools/sync_strip.py copies it
into the other repos.

    python3 tools/build.py
"""

import re
import datetime
import html
import json
import os

_now = datetime.datetime.now().astimezone()
BUILT_ISO = _now.strftime("%Y-%m-%dT%H:%M%z")
BUILT_ISO = BUILT_ISO[:-2] + ":" + BUILT_ISO[-2:]
BUILT_TEXT = f"{_now:%B} {_now.day}, {_now.year}, {_now.hour % 12 or 12}:{_now:%M} {_now:%p} {_now.tzname()}"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "public")
SITE = "https://wayback-labs.sf.archive.org/usaid-rebuilt/"
TITLE = "USAID, Rebuilt"
DESC = ""   # set after GROUPS, once the number of rebuilds is known
LABS = "https://wayback-labs.sf.archive.org/"
# PDF figures: written by tools/counts.py from the studio database. Never edit them by hand.
_C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "counts.json"), encoding="utf-8"))


def _day(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d:%B} {d.day}, {d.year}"


PDF_SITES = str(_C["sites"])
PDF_TOTAL = f'{_C["total"]:,}'
PDF_SEARCHABLE = f'{_C["searchable"]:,}'
PDF_GONE = f'{_C["gone"]:,}'
PDF_UNSURE = f'{_C["unsure"]:,}'
PDF_COUNT_DATE = _day(_C["counted"])
PDF_CHECKED = f'between {_day(_C["checked_first"])} and {_day(_C["checked_last"])}'
# Date of the last passing accessibility check (security-accessibility-checks.md); update after each re-run.
A11Y_ISO, A11Y_TEXT = "2026-12-26", "December 26, 2026"
B = "./"  # relative on index/about; the 404 page switches to SITE so it works at any depth
MAIL = "mailto:info@archive.org?subject=USAID%2C%20Rebuilt"
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()


def number_words(n):
    """0-999 in words, as the pages write a count at the start of a sentence."""
    if n >= 100:
        return _ONES[n // 100] + " hundred" + (" " + number_words(n % 100) if n % 100 else "")
    if n >= 20:
        return _TENS[n // 10 - 2] + ("-" + _ONES[n % 10] if n % 10 else "")
    return _ONES[n]

# Each rebuild's own tile text on the Wayback Labs page (waybacklabs tiles/<name>.menu, November 30, 2026).
GROUPS = [
    (
        "websites",
        "The websites",
        "USAID’s main website and related sites, page by page.",
        [
            (
                "usaid",
                "USAID Website Explorer",
                "Everything the Wayback Machine saved from usaid.gov and 428 related USAID sites before January 20, 2025: 4.25 million web pages, PDFs, videos and other files, browsable by format, by the site’s own menu or by site, with thumbnails. Clearly marked: what went offline on or after January 20, 2025, and, separately, what had already gone before.",
                "Under construction",
            ),
            (
                "usaid-www",
                "USAID.gov as of January 19, 2025, Rebuilt",
                "www.usaid.gov as it stood the day before the 2025 inauguration, rebuilt from Wayback Machine captures: about 151,000 pages, 62,800 PDFs and 9,000 documents, including pages removed years earlier, with search. Links to USAID’s other rebuilt sites open those rebuilds.",
                "",
            ),
            (
                "usaid-archives",
                "USAID’s 2012–2017 and 2017–2020 Websites, Rebuilt",
                "The frozen copies of usaid.gov that USAID kept online at 2012-2017.usaid.gov and 2017-2020.usaid.gov, offline since March 2025, rebuilt from Wayback Machine captures: about 48,500 pages and 17,000 PDFs and documents, served as they were captured, with search across both.",
                "",
            ),
            (
                "neglecteddiseases",
                "NeglectedDiseases.gov, Rebuilt",
                "USAID’s Neglected Tropical Disease Program site, offline since January 31, 2025, rebuilt as a static, read-only site from Wayback Machine copies: 645 pages and 54 PDFs, each the newest copy archived before it went down, with the site’s own look and full-text search.",
                "",
            ),
            (
                "feedthefuture",
                "FeedTheFuture.gov, Rebuilt",
                "The website of Feed the Future, as the Wayback Machine last saved it before it went offline in January 2025: about 2,050 pages of stories, news, country pages and resources, with the reports they link to and 465 documents from its earlier versions.",
                "",
            ),
            (
                "usaid-blog",
                "USAID Impact Blog, Rebuilt",
                "The posts of Impact, the official blog of the U.S. Agency for International Development, published at blog.usaid.gov from 2010 to 2018, rebuilt from copies saved by the Wayback Machine: 2,488 posts to read by date, topic, country or author, with search. USAID retired the blog in autumn 2023.",
                "",
            ),
            (
                "usaid-stories",
                "USAID Stories, Rebuilt",
                "The 59 photo and video stories USAID published at stories.usaid.gov from 2015 to 2021, rebuilt from copies saved by the Wayback Machine, with their photos and videos. USAID retired that site in autumn 2023.",
                "",
            ),
            (
                "pmi",
                "PMI.gov, Rebuilt",
                "The website of the President’s Malaria Initiative, as the Wayback Machine last saved it before the address began answering “temporarily unavailable” on January 31, 2025: 1,532 pages, 1,743 documents and 790 earlier documents.",
                "",
            ),
            (
                "workwithusaid",
                "WorkwithUSAID.gov, Rebuilt",
                "USAID’s resource hub for organizations that wanted to partner with it, as the Wayback Machine last saved it before January 20, 2025 (the last capture of any page is from February 3, 2025): 931 pages, with its 614 FAQs and 68 partner profiles, and 207 documents, plus pages saved from its earlier address, workwithusaid.org.",
                "",
            ),
            (
                "prosperafrica",
                "ProsperAfrica.gov, Rebuilt",
                "The website of Prosper Africa, the U.S. Government initiative connecting U.S. and African businesses, as the Wayback Machine saved it before February 1, 2025, when its home page became a notice from USAID: 474 pages and 71 documents.",
                "",
            ),
            (
                "childreninadversity",
                "ChildrenInAdversity.gov, Rebuilt",
                "The website of the U.S. Government’s Advancing Protection and Care for Children in Adversity strategy, as the Wayback Machine saved it before February 1, 2025, when its home page became a notice from USAID: 394 pages and 121 documents from its current edition and its 2014–2021 edition.",
                "",
            ),
            (
                "transition",
                "USAID’s previous website, Rebuilt",
                "transition.usaid.gov, USAID’s archive of its previous website, with its policy, program, press and country pages, from copies captured before January 20, 2025: 3,267 pages.",
                "",
            ),
            (
                "usaideasttimor",
                "USAID/East Timor, Rebuilt",
                "usaideasttimor.net, the website of USAID’s mission in East Timor, from copies captured before November 1, 2008: 176 pages.",
                "",
            ),
            (
                "usaid-eg",
                "USAID/Egypt (usaid-eg.org), Rebuilt",
                "usaid-eg.org, the earlier website of USAID’s mission in Egypt, from copies captured before August 1, 2007: 1,756 pages.",
                "",
            ),
            (
                "usaid-mk",
                "USAID/Macedonia (usaid.org.mk), Rebuilt",
                "usaid.org.mk, the earlier website of USAID’s mission in Macedonia, from copies captured before April 1, 2015: 549 pages.",
                "",
            ),
            (
                "usaid-ni",
                "USAID/Nicaragua (usaid.org.ni), Rebuilt",
                "usaid.org.ni, the earlier website of USAID’s mission in Nicaragua, from copies captured before January 1, 2006: 387 pages.",
                "",
            ),
            (
                "usaid-ba",
                "USAID/Bosnia and Herzegovina (usaid.ba), Rebuilt",
                "usaid.ba, the earlier website of USAID’s mission in Bosnia and Herzegovina, from copies captured before April 1, 2017: 683 pages.",
                "",
            ),
            (
                "usaid-kiev",
                "USAID/Ukraine, Moldova and Belarus, Rebuilt",
                "usaid.kiev.ua, the website of USAID’s regional mission for Ukraine, Moldova and Belarus, from copies captured before December 1, 2008: 1,616 pages.",
                "",
            ),
            (
                "usaid-ge",
                "USAID/Caucasus, Rebuilt",
                "usaid.org.ge, the earlier website of USAID’s Caucasus mission, from copies captured before August 1, 2008: 55 pages.",
                "",
            ),
            (
                "usaid-am",
                "USAID/Armenia (usaid.am), Rebuilt",
                "usaid.am, the earlier website of USAID’s mission in Armenia, from copies captured before August 1, 2009: 56 pages.",
                "",
            ),
            (
                "usaidbolivia",
                "USAID/Bolivia (usaidbolivia.org.bo), Rebuilt",
                "usaidbolivia.org.bo, the earlier website of USAID’s program in Bolivia, from copies captured before December 25, 2026: 48 pages.",
                "",
            ),
            (
                "usaidethiopia",
                "USAID/Ethiopia (usaidethiopia.org), Rebuilt",
                "usaidethiopia.org, the earlier website of USAID’s mission in Ethiopia, from copies captured before June 1, 2007: 133 pages.",
                "",
            ),
            (
                "usaid-sn",
                "USAID/Senegal (usaid-sn.org), Rebuilt",
                "usaid-sn.org, the earlier website of USAID’s mission in Senegal, from copies captured before December 25, 2026: 139 pages.",
                "",
            ),
            (
                "usaidbiz",
                "USAID Albania (usaidbiz), Rebuilt",
                "usaidbiz.shqiperiacom.info, a USAID Albania website, from copies captured before December 25, 2026: 115 pages.",
                "",
            ),
            (
                "usaidredso",
                "USAID/REDSO East Africa, Rebuilt",
                "usaidredso.org, the website of USAID’s regional office for East and Southern Africa (REDSO/ESA), from copies captured before June 1, 2007: 63 pages.",
                "",
            ),
        ],
    ),
    (
        "knowledge",
        "Learning and knowledge sites",
        "USAID’s Learning Lab, its “Links” sites and project archive sites, where staff and partners shared resources.",
        [
            (
                "usaidlearninglab",
                "USAID Learning Lab, Rebuilt",
                "usaidlearninglab.org, USAID’s website for collaborating, learning and adapting, monitoring and evaluation, as the Wayback Machine last saved it before January 20, 2025 (from January 31, 2025 its captures show “401 Authorization Required” and, later, errors): 6,558 pages, with its toolkits, resource library and Lab Notes blog, and 1,631 documents.",
                "",
            ),
            (
                "edu-links",
                "EducationLinks, Rebuilt",
                "edu-links.org, the website USAID created with resources for designing and managing education programs, as the Wayback Machine last saved it before January 20, 2025 (its last working copy of a page is from January 30, 2025): 4,315 pages of resources, learning blogs, events and announcements, and 3,855 documents.",
                "",
            ),
            (
                "land-links",
                "LandLinks, Rebuilt",
                "land-links.org, USAID’s knowledge-sharing website on land tenure and property rights, as the Wayback Machine last saved it before January 20, 2025 (from February 5, 2025 its captures show “This site is locked”): 3,904 pages of country profiles, projects, publications and blog posts, and 2,076 documents.",
                "",
            ),
            (
                "resiliencelinks",
                "ResilienceLinks, Rebuilt",
                "resiliencelinks.org, the website guided by USAID’s Center for Resilience, as the Wayback Machine last saved it before January 20, 2025 (from February 4, 2025 its captures are errors): 1,357 pages of resources, events and training, and 612 documents.",
                "",
            ),
            (
                "agrilinks",
                "Agrilinks, Rebuilt",
                "agrilinks.org, USAID’s online community for food security and agricultural development practitioners, as the Wayback Machine last saved it before January 20, 2025 (from February 6, 2025 its home page captures are redirects or errors): 9,784 pages of blog posts, events and activities, and 4,437 documents.",
                "",
            ),
            (
                "biodiversitylinks",
                "BiodiversityLinks, Rebuilt",
                "biodiversitylinks.org, USAID’s website for biodiversity conservation programming, as the Wayback Machine last saved it before January 20, 2025 (its later captures are errors or forwards): 5,581 pages of library items, projects and stories, and 6,893 documents.",
                "",
            ),
            (
                "climatelinks",
                "Climatelinks, Rebuilt",
                "climatelinks.org, USAID’s knowledge portal for climate and development practitioners, as the Wayback Machine last saved it before January 20, 2025 (its last home page copy is from February 3, 2025): 13,001 pages of blog posts, resources, events and projects, and 2,386 documents.",
                "",
            ),
            (
                "drglinks",
                "DRGLinks, Rebuilt",
                "drglinks.org, USAID’s website on democracy, human rights and governance, as the Wayback Machine last saved it before January 20, 2025 (no home page capture after February 7, 2025): 844 pages of resources, articles, events and training, and 108 documents.",
                "",
            ),
            (
                "genderlinks",
                "GenderLinks, Rebuilt",
                "genderlinks.org, the website developed for USAID’s Office of Gender Development, as the Wayback Machine last saved it before January 20, 2025 (its last working copy is from May 13, 2025): 395 pages of resources, updates and events, and 14 documents.",
                "",
            ),
            (
                "globalwaters",
                "Globalwaters.org, Rebuilt",
                "globalwaters.org, USAID’s water, sanitation and hygiene knowledge portal, as the Wayback Machine last saved it before January 20, 2025 (its captures from February 5, 2025 are mostly errors): 7,997 pages of resources, stories, events and country pages, and 1,615 documents.",
                "",
            ),
            (
                "healthmarketlinks",
                "HealthMarketLinks, Rebuilt",
                "healthmarketlinks.org, the USAID-hosted site for learning on health market development, as the Wayback Machine saved it before April 2025, when the address began showing another organisation’s website: 221 pages of highlights, resources and project pages, and 120 documents.",
                "",
            ),
            (
                "marketlinks",
                "Marketlinks, Rebuilt",
                "marketlinks.org, USAID’s website on market systems development, as the Wayback Machine last saved it before January 20, 2025 (its last home page copy is from February 15, 2025): 6,138 pages of blog posts, resources, events and a value chain wiki, and 3,125 documents.",
                "",
            ),
            (
                "advancingnutrition",
                "USAID Advancing Nutrition, Rebuilt",
                "advancingnutrition.org, the project archive site of USAID Advancing Nutrition, as the Wayback Machine last saved it (last home page copy May 14, 2025; later captures are errors): 3,982 pages of resources, news and country pages, and 2,073 documents.",
                "",
            ),
            (
                "allchildrenreading",
                "All Children Reading, Rebuilt",
                "allchildrenreading.org, the website of All Children Reading: A Grand Challenge for Development, as the Wayback Machine last saved it (last home page copy October 17, 2025): 896 pages of solutions, guides, research and news, and 149 documents.",
                "",
            ),
            (
                "fsnnetwork",
                "FSN Network, Rebuilt",
                "fsnnetwork.org, the Food Security and Nutrition Network website, as the Wayback Machine last saved it (last home page copy October 10, 2026): 5,966 pages of resources, events, grants and task forces, and 3,757 documents.",
                "",
            ),
            (
                "healthpolicyplus",
                "Health Policy Plus, Rebuilt",
                "healthpolicyplus.com, the website of the Health Policy Plus project, as the Wayback Machine last saved it before the address began showing a casino page in March 2026: 463 pages of publications, models and news, and 785 documents.",
                "",
            ),
            (
                "k4health",
                "K4Health, Rebuilt",
                "k4health.org, the Knowledge for Health website, as the Wayback Machine saved it while it showed K4Health (copies from 2019; from 2024 the address showed unrelated pages): 13,345 pages of toolkits, blog posts and resources, and 1,828 documents.",
                "",
            ),
            (
                "spring-nutrition",
                "SPRING, Rebuilt",
                "spring-nutrition.org, the archive site of the USAID-funded SPRING nutrition project, as the Wayback Machine last saved it before redirects and a 403 error began in October 2026: 3,621 pages of publications, activities and country pages, and 1,333 documents.",
                "",
            ),
            (
                "usaidgems",
                "USAID GEMS, Rebuilt",
                "usaidgems.org, the Global Environmental Management Support Project website, as the Wayback Machine saved it before the address expired in 2024: 163 pages of environmental compliance guidance and sector guidelines, and 751 documents.",
                "",
            ),
            (
                "urban-links",
                "Urban Links, Rebuilt",
                "urban-links.org, USAID’s website about its work in cities, as the Wayback Machine last saved it before January 20, 2025 (on February 5, 2025 its home page showed “This site is locked”): 2,103 pages of projects, resources, blog posts and news, and 492 documents.",
                "",
            ),
            (
                "rmportal",
                "RMPortal, Rebuilt",
                "rmportal.net, USAID's Natural Resource Management and Development Portal, with a library, training material, tools and news, from copies captured 2006–2022 (from September 2022 the address shows another page): 10,157 pages.",
                "",
            ),
            (
                "igwg",
                "Interagency Gender Working Group, Rebuilt",
                "igwg.org, the website of the Interagency Gender Working Group, with resources, trainings and events on gender equity and health, from copies captured 2005–2025: 3,322 pages.",
                "",
            ),
            (
                "mcsprogram",
                "Maternal and Child Survival Program, Rebuilt",
                "mcsprogram.org, the website of the Maternal and Child Survival Program, a USAID program that ended in December 2019: 1,494 pages.",
                "",
            ),
            (
                "advancingpartners",
                "Advancing Partners & Communities, Rebuilt",
                "advancingpartners.org, the archive website of the Advancing Partners & Communities project, which ended in December 2019, from copies captured 2013–2024: 1,283 pages.",
                "",
            ),
            (
                "nutritioninnovationlab",
                "Nutrition Innovation Lab, Rebuilt",
                "nutritioninnovationlab.org, the website of the Feed the Future Innovation Lab for Nutrition, with publications, events and country work (when checked on December 24, 2026 the address showed a betting page): 1,538 pages.",
                "",
            ),
            (
                "hciproject",
                "Health Care Improvement Portal, Rebuilt",
                "hciproject.org, the USAID Health Care Improvement Portal, from copies captured 2008–2014 (from April 2016 the home page address shows other sites): 589 pages.",
                "",
            ),
            (
                "encapafrica",
                "ENCAP Africa, Rebuilt",
                "encapafrica.org, a website of USAID's Africa Bureau with environmental compliance training courses and material, from copies captured 2002–2019 (later copies are of a remake that carried betting posts): 242 pages.",
                "",
            ),
            (
                "frameweb",
                "FRAMEweb, Rebuilt",
                "frameweb.org, FRAMEweb, a peer-to-peer network of natural resource management practitioners, from copies captured 2001–2023 (from September 24, 2023 the home page copies are betting pages): 1,839 pages.",
                "",
            ),
            (
                "egateg",
                "USAID Economic Growth, Rebuilt",
                "egateg.usaid.gov, the economic growth resource website of USAID, as the Wayback Machine saved it in 2012–2015: 2,381 pages.",
                "",
            ),
            (
                "microlinks",
                "microLINKS, Rebuilt",
                "microlinks.org, microLINKS, USAID’s knowledge-sharing website on microenterprise development, from copies captured before January 1, 2022 (the home page copy of January 4, 2022 is a gambling blog): 4,074 pages.",
                "",
            ),
            (
                "e2aproject",
                "E2A: Evidence to Action, Rebuilt",
                "e2aproject.org, the website of the Evidence to Action project, from copies captured before March 1, 2025 (the home page copy of March 3, 2025 is a betting page): 709 pages.",
                "",
            ),
            (
                "leafasia",
                "USAID LEAF, Rebuilt",
                "leafasia.org, the website of USAID’s Lowering Emissions in Asia’s Forests program, from copies captured before August 1, 2022 (the home page copy of September 1, 2022 is a betting page): 886 pages.",
                "",
            ),
            (
                "usaidrdw",
                "USAID Wildlife Asia, Rebuilt",
                "usaidrdw.org, the website of USAID Wildlife Asia on reducing demand for wildlife, from copies captured before May 1, 2026 (the home page copy of May 1, 2026 is a betting page): 656 pages.",
                "",
            ),
            (
                "phrplus",
                "PHRplus, Rebuilt",
                "phrplus.org, the website of the Partners for Health Reformplus project, from copies captured before January 1, 2017 (copies from 2017 include an inserted payday loan link): 208 pages.",
                "",
            ),
            (
                "postabortioncare",
                "Postabortion Care, Rebuilt",
                "postabortioncare.org, a resource website on postabortion care, from copies captured before November 1, 2025 (when checked on December 24, 2026 the address forwarded to a betting portal): 120 pages.",
                "",
            ),
            (
                "africairs",
                "Africa Indoor Residual Spraying, Rebuilt",
                "africairs.net, the website of the President’s Malaria Initiative’s Africa Indoor Residual Spraying project, from copies captured before January 1, 2025 (the home page copy of March 4, 2025 is a betting page): 304 pages.",
                "",
            ),
            (
                "rtachesn",
                "Research Technical Assistance Center, Rebuilt",
                "rtachesn.org, the website of the Research Technical Assistance Center, from copies captured before January 1, 2026 (the home page copy of January 6, 2026 is a betting page): 409 pages.",
                "",
            ),
            (
                "satradehub",
                "Southern Africa Trade Hub, Rebuilt",
                "satradehub.org, the website of the Southern Africa Trade Hub, from copies captured before January 1, 2022 (copies of the home page from April 2022 are an empty page and then another site): 1,414 pages.",
                "",
            ),
            (
                "policyproject",
                "The POLICY Project, Rebuilt",
                "policyproject.com, the website of the POLICY Project, from copies captured before January 1, 2025 (the home page copy of February 7, 2026 is an expired-registration notice): 1,120 pages.",
                "",
            ),
            (
                "eatradehub",
                "East Africa Trade and Investment Hub, Rebuilt",
                "eatradehub.org, the website of the USAID East Africa Trade and Investment Hub, from copies captured before June 1, 2023 (the home page copy of June 13, 2023 is an online loans page): 1,732 pages.",
                "",
            ),
            (
                "ehproject",
                "Environmental Health Project, Rebuilt",
                "ehproject.org, the website of Environmental Health at USAID, from copies captured before November 1, 2022 (from December 2022 the home page copies are of another site, a health blog): 349 pages.",
                "",
            ),
            (
                "usaidlandtenure",
                "Land Tenure and Property Rights Portal, Rebuilt",
                "usaidlandtenure.net, USAID’s Land Tenure and Property Rights Portal, from copies captured before January 1, 2017 (copies from 2019 on are placeholder and betting pages): 941 pages.",
                "",
            ),
            (
                "actntdswest",
                "Act to End NTDs | West, Rebuilt",
                "actntdswest.org, the website of USAID’s Act to End Neglected Tropical Diseases | West program, from copies captured before January 1, 2026 (the home page copy of August 18, 2026 is an online casino page): 221 pages.",
                "",
            ),
            (
                "c-changeprogram",
                "C-Change, Rebuilt",
                "c-changeprogram.org, the website of the C-Change (Communication for Change) program, from copies captured before January 1, 2020 (the home page copy of January 19, 2022 carries inserted cryptocurrency trading links): 462 pages.",
                "",
            ),
            (
                "qaproject",
                "Quality Assurance Project, Rebuilt",
                "qaproject.org, the website of the Quality Assurance Project, from copies captured before January 1, 2016 (the home page copy of March 21, 2016 is a page in Japanese about nightclub jobs): 326 pages.",
                "",
            ),
            (
                "pvo",
                "U.S. PVO Registry, Rebuilt",
                "pvo.usaid.gov, USAID’s registry of U.S. private voluntary organizations, from copies captured before January 1, 2017: 65 pages.",
                "",
            ),
            (
                "trainethelp",
                "TraiNet Help, Rebuilt",
                "trainethelp.usaid.gov, the support site for TraiNet, USAID’s participant training system, from copies captured before January 1, 2019: 1,197 pages.",
                "",
            ),
            (
                "africastories",
                "USAID in Africa: Success Stories, Rebuilt",
                "africastories.usaid.gov, USAID’s success stories from Africa, from copies captured before January 1, 2014: 725 pages.",
                "",
            ),
            (
                "africaphotos",
                "USAID in Africa: Photo Library, Rebuilt",
                "africaphotos.usaid.gov, USAID’s Africa photo library, from copies captured before January 1, 2014: 43 pages.",
                "",
            ),
            (
                "ict",
                "ICT@USAID, Rebuilt",
                "ict.usaid.gov, ICT@USAID, on information and communication technology for development, from copies captured before January 1, 2014: 782 pages.",
                "",
            ),
            (
                "forward",
                "USAID Forward, Rebuilt",
                "forward.usaid.gov, the website of the USAID Forward reforms, from copies captured before January 1, 2013: 45 pages.",
                "",
            ),
            (
                "50th",
                "USAID’s 50th Anniversary, Rebuilt",
                "50.usaid.gov, the website for USAID’s 50th anniversary, from copies captured before January 1, 2016: 102 pages.",
                "",
            ),
            (
                "hurricane",
                "USAID Hurricane Relief, Rebuilt",
                "hurricane.info.usaid.gov, USAID’s hurricane relief and reconstruction pages, from copies captured before January 1, 2014: 97 pages.",
                "",
            ),
            (
                "ghiqc",
                "USAID Global Health IQCs, Rebuilt",
                "ghiqc.usaid.gov, the website on USAID’s global health contracting vehicles, from copies captured before January 1, 2014: 72 pages.",
                "",
            ),
            (
                "5thbday",
                "Every Child Deserves a 5th Birthday, Rebuilt",
                "5thbday.usaid.gov, the website of USAID’s 5th Birthday child survival campaign, from copies captured before January 1, 2017: 127 pages.",
                "",
            ),
            (
                "africanstrategies4health",
                "African Strategies for Health, Rebuilt",
                "africanstrategies4health.org, the website of the African Strategies for Health project, from copies captured before January 1, 2025: 322 pages.",
                "",
            ),
            (
                "stoppingassuccess",
                "Stopping As Success, Rebuilt",
                "stoppingassuccess.org, the website of Stopping As Success, from copies captured before January 1, 2026: 110 pages.",
                "",
            ),
            (
                "swpwater",
                "Sustainable Water Partnership, Rebuilt",
                "swpwater.org, the website of the Sustainable Water Partnership, from copies captured before August 1, 2022: 252 pages.",
                "",
            ),
            (
                "usaidlea",
                "Leer y Aprender, Rebuilt",
                "usaidlea.org, the website of USAID’s Leer y Aprender (Reading and Learning) project, from copies captured before October 1, 2026: 250 pages.",
                "",
            ),
            (
                "ccmcentral",
                "CCM Central, Rebuilt",
                "ccmcentral.com, CCM Central, on integrated community case management, from copies captured before January 1, 2020: 1,034 pages.",
                "",
            ),
            (
                "healthcommcapacity",
                "Health Communication Capacity Collaborative, Rebuilt",
                "healthcommcapacity.org, the website of the Health Communication Capacity Collaborative (HC3), from copies captured before April 15, 2026: 2,447 pages.",
                "",
            ),
            (
                "healthpolicyproject",
                "Health Policy Project, Rebuilt",
                "healthpolicyproject.com, the website of the Health Policy Project, from copies captured before December 25, 2026: 993 pages.",
                "",
            ),
            (
                "respond-project",
                "RESPOND Project, Rebuilt",
                "respond-project.org, the website of the RESPOND Project, from copies captured before October 1, 2024: 298 pages.",
                "",
            ),
            (
                "iuwashplus",
                "IUWASH PLUS, Rebuilt",
                "iuwashplus.or.id, the website of USAID IUWASH PLUS, a water, sanitation and hygiene project in Indonesia, from copies captured before March 1, 2023: 1,182 pages.",
                "",
            ),
            (
                "ingenaes",
                "INGENAES, Rebuilt",
                "ingenaes.illinois.edu, the website of INGENAES, on gender and nutrition in agricultural extension, from copies captured before December 25, 2026: 129 pages.",
                "",
            ),
            (
                "meas",
                "MEAS, Rebuilt",
                "meas.illinois.edu, the website of Modernizing Extension and Advisory Services (MEAS), from copies captured before December 25, 2026: 48 pages.",
                "",
            ),
            (
                "ipmil",
                "IPM Innovation Lab, Rebuilt",
                "ipmil.oired.vt.edu, the website of the Feed the Future Integrated Pest Management Innovation Lab, from copies captured before December 25, 2026: 64 pages.",
                "",
            ),
            (
                "evidenceproject",
                "The Evidence Project, Rebuilt",
                "evidenceproject.popcouncil.org, the website of the Evidence Project, on family planning research, from copies captured before December 25, 2026: 329 pages.",
                "",
            ),
            (
                "sbccimplementationkits",
                "SBCC Implementation Kits, Rebuilt",
                "sbccimplementationkits.org, the Social and Behavior Change Communication Implementation Kits website, from copies captured before December 25, 2026: 1,185 pages.",
                "",
            ),
            (
                "ghfp",
                "Global Health Fellows Program, Rebuilt",
                "ghfp.net, the website of the Global Health Fellows Program, from copies captured before December 25, 2026: 107 pages.",
                "",
            ),
            (
                "globalreadingnetwork",
                "Global Reading Network, Rebuilt",
                "globalreadingnetwork.net, the website of the Global Reading Network, from copies captured before December 25, 2026: 1,847 pages.",
                "",
            ),
            (
                "usaidprojectstarter",
                "Project Starter, Rebuilt",
                "usaidprojectstarter.org, Project Starter, USAID’s site of project design and monitoring toolkits, from copies captured before June 1, 2018: 328 pages.",
                "",
            ),
            (
                "bteggplant",
                "Insect-Resistant Eggplant Partnership, Rebuilt",
                "bteggplant.cornell.edu, the website of the Feed the Future Insect-Resistant Eggplant Partnership, from copies captured before December 25, 2026: 342 pages.",
                "",
            ),
            (
                "speed-program",
                "SPEED Mozambique, Rebuilt",
                "speed-program.com, the website of SPEED, a program on the business environment in Mozambique, from copies captured before July 1, 2025: 2,239 pages.",
                "",
            ),
            (
                "partneringforinnovation",
                "Partnering for Innovation, Rebuilt",
                "partneringforinnovation.org, the website of Feed the Future Partnering for Innovation, from copies captured before February 1, 2023: 210 pages.",
                "",
            ),
            (
                "ngoconnect",
                "NGOConnect, Rebuilt",
                "ngoconnect.net, NGOConnect, a site for civil society organizations, from copies captured before October 1, 2026: 2,246 pages.",
                "",
            ),
            (
                "globalhealthknowledge",
                "Global Health Knowledge Collaborative, Rebuilt",
                "globalhealthknowledge.org, the website of the Global Health Knowledge Collaborative and its indicator library, from copies captured before December 25, 2026: 353 pages.",
                "",
            ),
            (
                "usaid-ecoasia",
                "ECO-Asia, Rebuilt",
                "usaid.eco-asia.org, the website of ECO-Asia, a USAID regional environment program, from copies captured before December 25, 2026: 116 pages.",
                "",
            ),
            (
                "dbe-usaid",
                "Decentralized Basic Education, Rebuilt",
                "dbe-usaid.org, the website of the Decentralized Basic Education project in Indonesia, from copies captured before May 1, 2013: 1,402 pages.",
                "",
            ),
            (
                "flexfund",
                "Flexible Fund, Rebuilt",
                "flexfund.org, the website of the USAID PVO/NGO Flexible Fund for family planning, from copies captured before May 1, 2016: 32 pages.",
                "",
            ),
            (
                "allianceforresilientcoffee",
                "Alliance for Resilient Coffee, Rebuilt",
                "allianceforresilientcoffee.org, the website of the Alliance for Resilient Coffee, from copies captured before November 1, 2021: 33 pages.",
                "",
            ),
            (
                "policylinkglobal",
                "Policy LINK, Rebuilt",
                "policylinkglobal.org, the website of USAID Policy LINK, from copies captured before September 1, 2026: 88 pages.",
                "",
            ),
            (
                "populationreports",
                "Population Reports, Rebuilt",
                "populationreports.org, the website of the journal Population Reports, from the INFO Project, from copies captured before January 1, 2009: 36 pages.",
                "",
            ),
            (
                "wvb-nobojatra",
                "Nobo Jatra, Rebuilt",
                "wvb-nobojatra.org, the website of Nobo Jatra, a food security activity in Bangladesh, from copies captured before November 1, 2025: 231 pages.",
                "",
            ),
            (
                "ccrdproject",
                "CCRD, Rebuilt",
                "ccrdproject.com, the website of USAID’s Climate Change Resilient Development (CCRD) project, from copies captured before December 25, 2026: 166 pages.",
                "",
            ),
            (
                "usaidmomentum",
                "USAID MOMENTUM, Rebuilt",
                "usaidmomentum.org, the website of USAID MOMENTUM, from copies captured before February 1, 2025: 2,821 pages.",
                "",
            ),
            (
                "shouhardo",
                "SHOUHARDO III, Rebuilt",
                "shouhardo.carebangladesh.org, the website of the SHOUHARDO III food security activity in Bangladesh, from copies captured before December 1, 2024: 519 pages.",
                "",
            ),
            (
                "westafricatradehub",
                "West Africa Trade & Investment Hub, Rebuilt",
                "westafricatradehub.com, the website of the West Africa Trade & Investment Hub, from copies captured before October 1, 2025: 946 pages.",
                "",
            ),
            (
                "capacityproject",
                "Capacity Project, Rebuilt",
                "capacityproject.org, the website of the Capacity Project, on the health workforce, from copies captured before December 25, 2026: 1,015 pages.",
                "",
            ),
            (
                "theliftproject",
                "LIFT II, Rebuilt",
                "theliftproject.org, the website of LIFT II, on livelihoods and food security for households affected by HIV, from copies captured before May 1, 2021: 161 pages.",
                "",
            ),
            (
                "usaid-acceso",
                "USAID-ACCESO, Rebuilt",
                "usaid-acceso.org, the website of USAID-ACCESO, a project in western Honduras, from copies captured before June 1, 2023: 31 pages.",
                "",
            ),
            (
                "fantaproject",
                "FANTA, Rebuilt",
                "fantaproject.org, the website of the Food and Nutrition Technical Assistance III Project (FANTA), from copies captured before December 25, 2026: 1,412 pages.",
                "",
            ),
            (
                "fistulacare",
                "Fistula Care Plus, Rebuilt",
                "fistulacare.org, the website of Fistula Care Plus, from copies captured before December 25, 2026: 936 pages.",
                "",
            ),
            (
                "shopsplusproject",
                "SHOPS Plus, Rebuilt",
                "shopsplusproject.org, the website of SHOPS Plus, on private sector health, from copies captured before December 25, 2026: 1,615 pages.",
                "",
            ),
            (
                "thehealthcompass",
                "The Health COMpass, Rebuilt",
                "thehealthcompass.org, The Health COMpass, a library of health communication materials, from copies captured before December 25, 2026: 2,749 pages.",
                "",
            ),
            (
                "usaidassist",
                "USAID ASSIST, Rebuilt",
                "usaidassist.org, the website of the USAID ASSIST Project, on health care improvement, from copies captured before December 25, 2026: 1,674 pages.",
                "",
            ),
            (
                "sari-energy",
                "SARI/Energy, Rebuilt",
                "sari-energy.org, the website of the South Asia Regional Initiative for Energy Integration (SARI/EI), from copies captured before December 25, 2026: 3,370 pages.",
                "",
            ),
            (
                "oneocean",
                "OneOcean, Rebuilt",
                "oneocean.org, OneOcean, a site on coastal and fisheries management in the Philippines, from copies captured before December 25, 2026: 1,052 pages.",
                "",
            ),
            (
                "prime-ethiopia",
                "PRIME Ethiopia, Rebuilt",
                "prime-ethiopia.org, the website of PRIME, a project on inclusive markets in Ethiopia, from copies captured before December 25, 2026: 191 pages.",
                "",
            ),
            (
                "lmgforhealth",
                "LMG for Health, Rebuilt",
                "lmgforhealth.org, the website of the Leadership, Management and Governance Project (LMG), from copies captured before October 1, 2020: 1,631 pages.",
                "",
            ),
            (
                "livestocklab",
                "Livestock Systems Innovation Lab, Rebuilt",
                "livestocklab.ifas.ufl.edu, the website of the Feed the Future Innovation Lab for Livestock Systems, from copies captured before December 25, 2026: 194 pages.",
                "",
            ),
            (
                "ovcsupport",
                "OVC Support, Rebuilt",
                "ovcsupport.org, OVC Support, a site on children affected by HIV and AIDS, from copies captured before December 25, 2026: 476 pages.",
                "",
            ),
            (
                "hrh2030",
                "HRH2030, Rebuilt",
                "hrh2030program.org, the website of the HRH2030 Program, on the health workforce, from copies captured before December 25, 2026: 958 pages.",
                "",
            ),
            (
                "usaid-tlp",
                "Transformational Leadership Program, Rebuilt",
                "usaid-tlp-sp.org, the website of the Transformational Leadership Program’s scholarships and partnerships, from copies captured before January 1, 2025: 414 pages.",
                "",
            ),
            (
                "foodaidquality",
                "Food Aid Quality Review, Rebuilt",
                "foodaidquality.org, the website of the Food Aid Quality Review, from copies captured before January 1, 2023: 307 pages.",
                "",
            ),
        ],
    ),
    (
        "hosts",
        "Mission and program sites on usaid.gov",
        "Websites that USAID ran on its own usaid.gov subaddresses: country missions and program sites.",
        [
            (
                "albania",
                "USAID/Albania, Rebuilt",
                "albania.usaid.gov, the website of the USAID mission in Albania, in Albanian and English, as the Wayback Machine last saved it (last home page copy July 27, 2013; later home page copies are redirects): 2,474 pages.",
                "",
            ),
            (
                "ukraine",
                "USAID/Ukraine, Rebuilt",
                "ukraine.usaid.gov, the website of the USAID mission in Ukraine, in Ukrainian and English, as the Wayback Machine last saved it (last home page copy August 14, 2013; later home page copies are redirects): 13,555 pages.",
                "",
            ),
            (
                "georgia",
                "USAID/Georgia, Rebuilt",
                "georgia.usaid.gov, the website of the USAID mission in Georgia, in Georgian and English, as the Wayback Machine last saved it (last home page copy August 7, 2013; later home page copies are redirects): 7,025 pages.",
                "",
            ),
            (
                "moldova",
                "USAID/Moldova, Rebuilt",
                "moldova.usaid.gov, the website of the USAID mission in Moldova, as the Wayback Machine last saved it (last home page copy August 24, 2013; later home page copies are redirects): 13,282 pages.",
                "",
            ),
            (
                "kenya",
                "USAID/Kenya, Rebuilt",
                "kenya.usaid.gov, the website of the USAID mission in Kenya, with program and project pages, as the Wayback Machine last saved it (last home page copy July 28, 2013; later home page copies are redirects): 9,543 pages.",
                "",
            ),
            (
                "sa",
                "USAID/Southern Africa, Rebuilt",
                "sa.usaid.gov, the website of the USAID missions in Southern Africa and South Africa, as the Wayback Machine last saved it (last home page copy July 25, 2013; later home page copies are redirects): 46,136 pages.",
                "",
            ),
            (
                "haiti",
                "USAID/Haiti, Rebuilt",
                "haiti.usaid.gov, the website of the USAID mission in Haiti, with many reports as PDF files, as the Wayback Machine last saved it (last home page copy August 27, 2013; later home page copies are redirects): 6,280 pages.",
                "",
            ),
            (
                "philippines",
                "USAID/Philippines, Rebuilt",
                "philippines.usaid.gov, the website of the USAID mission in the Philippines, as the Wayback Machine last saved it (last home page copy September 21, 2013; later home page copies are redirects): 4,511 pages.",
                "",
            ),
            (
                "afghanistan",
                "USAID/Afghanistan, Rebuilt",
                "afghanistan.usaid.gov, the website of the USAID mission in Afghanistan, as the Wayback Machine last saved it (copies from 2013; later home page copies are redirects): 3,383 pages.",
                "",
            ),
            (
                "belarus",
                "USAID/Belarus, Rebuilt",
                "belarus.usaid.gov, the website of the USAID mission in Belarus, as the Wayback Machine last saved it (last home page copy August 31, 2013; later home page copies are redirects): 24,849 pages.",
                "",
            ),
            (
                "partnerships",
                "USAID Global Partnerships, Rebuilt",
                "partnerships.usaid.gov, USAID’s Global Partnerships website, a database of partnerships, as the Wayback Machine last saved it (last home page copy May 18, 2021): 6,098 pages.",
                "",
            ),
            (
                "aidsfree",
                "AIDSFree, Rebuilt",
                "aidsfree.usaid.gov, the AIDSFree project website, with HIV resources and guidance, as the Wayback Machine last saved it (last home page copy December 16, 2019): 4,725 pages.",
                "",
            ),
            (
                "procurement",
                "USAID Procurement, Rebuilt",
                "procurement.usaid.gov, USAID’s procurement website, with announcements and discussion forums, as the Wayback Machine last saved it (last home page copy June 30, 2023): 7,276 pages.",
                "",
            ),
            (
                "senegal",
                "USAID/Senegal, Rebuilt",
                "senegal.usaid.gov, the website of the USAID mission in Senegal, as the Wayback Machine last saved it (its home page captures from October 25, 2013 on are forwards to other addresses, the first to usaid.gov): 3,741 pages.",
                "",
            ),
            (
                "centralasia",
                "USAID/Central Asia, Rebuilt",
                "centralasia.usaid.gov, the website of the USAID mission in Central Asia, in English and Russian, with many reports as PDF files, as the Wayback Machine last saved it (its home page captures from October 25, 2013 on are forwards to other addresses, the first to usaid.gov): 2,361 pages.",
                "",
            ),
            (
                "russia",
                "USAID/Russia, Rebuilt",
                "russia.usaid.gov, the website of the USAID mission in Russia, in English and Russian, as the Wayback Machine last saved it (its home page captures from February 15, 2013 on are forwards to other addresses, the first to usaid.gov): 2,475 pages.",
                "",
            ),
            (
                "indonesia",
                "USAID/Indonesia, Rebuilt",
                "indonesia.usaid.gov, the website of the USAID mission in Indonesia, with reports as PDF files, as the Wayback Machine last saved it (its home page captures from October 23, 2013 on are forwards to other addresses, the first to usaid.gov): 1,424 pages.",
                "",
            ),
            (
                "romania",
                "USAID/Romania, Rebuilt",
                "romania.usaid.gov, the website of the USAID mission in Romania, as the Wayback Machine last saved it (last home page copy May 27, 2010; on December 23, 2026 the Wayback Machine held no later capture of it): 1,625 pages.",
                "",
            ),
            (
                "brazil",
                "USAID/Brazil, Rebuilt",
                "brazil.usaid.gov, the website of the USAID mission in Brazil, as the Wayback Machine last saved it (its home page captures from October 31, 2013 on are forwards to other addresses, the first to usaid.gov): 1,577 pages.",
                "",
            ),
            (
                "timor-leste",
                "USAID/Timor-Leste, Rebuilt",
                "timor-leste.usaid.gov, the website of the USAID mission in Timor-Leste, as the Wayback Machine last saved it (its home page captures from November 10, 2013 on are forwards to other addresses, the first to usaid.gov): 2,189 pages.",
                "",
            ),
            (
                "bulgaria",
                "USAID/Bulgaria, Rebuilt",
                "bulgaria.usaid.gov, the website of the USAID mission in Bulgaria, as the Wayback Machine last saved it (its home page captures from August 23, 2014 on are forwards to other addresses, the first to usaid.gov): 1,199 pages.",
                "",
            ),
            (
                "colombia",
                "USAID/Colombia, Rebuilt",
                "colombia.usaid.gov, the website of the USAID mission in Colombia, as the Wayback Machine last saved it (its home page captures from December 2, 2013 on are forwards to other addresses, the first to usaid.gov): 1,192 pages.",
                "",
            ),
            (
                "armenia",
                "USAID/Armenia, Rebuilt",
                "armenia.usaid.gov, the website of the USAID mission in Armenia, as the Wayback Machine last saved it (its home page captures from March 31, 2014 on are forwards to other addresses, the first to usaid.gov): 1,270 pages.",
                "",
            ),
            (
                "vietnam",
                "USAID/Vietnam, Rebuilt",
                "vietnam.usaid.gov, the website of the USAID mission in Vietnam, as the Wayback Machine last saved it (its home page captures from March 27, 2014 on are forwards to other addresses, the first to usaid.gov): 1,666 pages.",
                "",
            ),
            (
                "eastafrica",
                "USAID/East Africa, Rebuilt",
                "eastafrica.usaid.gov, the website of USAID/East Africa, with reports as PDF files, as the Wayback Machine last saved it (its home page captures from August 27, 2013 on are forwards to other addresses, the first to usaid.gov): 842 pages.",
                "",
            ),
            (
                "ethiopia",
                "USAID/Ethiopia, Rebuilt",
                "ethiopia.usaid.gov, the website of the USAID mission in Ethiopia, as the Wayback Machine saved it up to 2013 (its capture of March 26, 2014 is a forward to www.usaid.gov): 554 pages.",
                "",
            ),
            (
                "mongolia",
                "USAID/Mongolia, Rebuilt",
                "mongolia.usaid.gov, the website of the USAID mission in Mongolia, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 218 pages.",
                "",
            ),
            (
                "nicaragua",
                "USAID/Nicaragua, Rebuilt",
                "nicaragua.usaid.gov, the website of the USAID mission in Nicaragua, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 222 pages.",
                "",
            ),
            (
                "iraq",
                "USAID/Iraq, Rebuilt",
                "iraq.usaid.gov, the website of the USAID mission in Iraq, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 380 pages.",
                "",
            ),
            (
                "paraguay",
                "USAID/Paraguay, Rebuilt",
                "paraguay.usaid.gov, the website of the USAID mission in Paraguay, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 616 pages.",
                "",
            ),
            (
                "ecuador",
                "USAID/Ecuador, Rebuilt",
                "ecuador.usaid.gov, the website of the USAID mission in Ecuador, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 484 pages.",
                "",
            ),
            (
                "nigeria",
                "USAID/Nigeria, Rebuilt",
                "nigeria.usaid.gov, the website of the USAID mission in Nigeria, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 351 pages.",
                "",
            ),
            (
                "serbia",
                "USAID/Serbia and Montenegro, Rebuilt",
                "serbia.usaid.gov, the website of the USAID mission in Serbia and Montenegro, from copies captured before January 1, 2014: 994 pages.",
                "",
            ),
            (
                "cambodia",
                "USAID/Cambodia, Rebuilt",
                "cambodia.usaid.gov, the website of the USAID mission in Cambodia, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 280 pages.",
                "",
            ),
            (
                "liberia",
                "USAID/Liberia, Rebuilt",
                "liberia.usaid.gov, the website of the USAID mission in Liberia, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 320 pages.",
                "",
            ),
            (
                "azerbaijan",
                "USAID/Azerbaijan, Rebuilt",
                "azerbaijan.usaid.gov, the website of the USAID mission in Azerbaijan, as the Wayback Machine saved it up to 2013, from copies captured before January 1, 2014: 172 pages.",
                "",
            ),
            (
                "jordan",
                "USAID/Jordan, Rebuilt",
                "jordan.usaid.gov, the website of the USAID mission in Jordan, as the Wayback Machine saved it up to 2012, from copies captured before January 1, 2014: 592 pages.",
                "",
            ),
            (
                "jamaica",
                "USAID/Jamaica, Rebuilt",
                "jamaica.usaid.gov, the website of the USAID mission in Jamaica, as the Wayback Machine saved it up to 2010, from copies captured before January 1, 2014: 236 pages.",
                "",
            ),
            (
                "usaid-info",
                "USAID information server, Rebuilt",
                "info.usaid.gov, an early USAID web server, from copies captured before January 20, 2025: 4,937 pages.",
                "",
            ),
            (
                "www-origin",
                "USAID origin server (www), Rebuilt",
                "www-origin.usaid.gov, a server behind www.usaid.gov, from copies captured before January 20, 2025: 4,023 pages.",
                "",
            ),
            (
                "uatweb",
                "USAID.gov (test copy), Rebuilt",
                "uatweb.usaid.gov, a test copy of www.usaid.gov, from copies captured before January 20, 2025: 4,365 pages.",
                "",
            ),
            (
                "oig",
                "USAID Office of Inspector General, Rebuilt",
                "oig.usaid.gov, the website of USAID’s Office of Inspector General, from copies captured before January 20, 2025: 13,629 pages.",
                "",
            ),
            (
                "forums-info",
                "USAID discussion forums, Rebuilt",
                "forums.info.usaid.gov, USAID’s discussion forum server, from copies captured before January 20, 2025: 76 pages.",
                "",
            ),
            (
                "gemini-info",
                "USAID Gemini server, Rebuilt",
                "gemini.info.usaid.gov, a USAID application server, from copies captured before January 20, 2025: 37 pages.",
                "",
            ),
            (
                "library-info",
                "USAID Library server, Rebuilt",
                "library.info.usaid.gov, the USAID Library’s server, from copies captured before January 20, 2025: 5 pages.",
                "",
            ),
            (
                "serbia-montenegro",
                "USAID/Serbia and Montenegro, Rebuilt",
                "serbia-montenegro.usaid.gov, the website of USAID’s mission in Serbia and Montenegro, from copies captured before January 20, 2025: 623 pages.",
                "",
            ),
            (
                "gaia",
                "USAID Gaia server, Rebuilt",
                "gaia.usaid.gov, an early USAID web server, 1998 to 2007, from copies captured before January 20, 2025: 1,892 pages.",
                "",
            ),
            (
                "explorer",
                "Foreign Aid Explorer, Rebuilt",
                "explorer.usaid.gov, Foreign Aid Explorer, USAID’s data on U.S. foreign assistance by country and agency, from copies captured before January 20, 2025: 154 pages.",
                "",
            ),
            (
                "scms",
                "Supply Chain Management System, Rebuilt",
                "scms.usaid.gov, the Supply Chain Management System site, on global health commodities, from copies captured before January 20, 2025: 5 pages.",
                "",
            ),
            (
                "origin",
                "USAID origin server (policy files), Rebuilt",
                "origin.usaid.gov, a server behind www.usaid.gov, from which many agency policy (ADS) files were saved, from copies captured before January 20, 2025: 1 page.",
                "",
            ),
            (
                "map",
                "USAID project map, Rebuilt",
                "map.usaid.gov, USAID’s interactive map of its projects (Aid Tracker), from copies captured before January 20, 2025: 3 pages.",
                "",
            ),
            (
                "staffcare",
                "USAID Staff Care, Rebuilt",
                "staffcare.usaid.gov, the site of USAID’s Staff Care program for employees, from copies captured before January 1, 2018: 17 pages.",
                "",
            ),
            (
                "pages",
                "USAID pages, Rebuilt",
                "pages.usaid.gov, a USAID host for small sites, reports and presentations, from copies captured before January 1, 2023: 1 page.",
                "",
            ),
            (
                "extra",
                "USAID Extra, Rebuilt",
                "extra.usaid.gov, a USAID host for partner training material, from copies captured before January 1, 2022: 40 pages.",
                "",
            ),
            (
                "eads",
                "USAID Data Services, Rebuilt",
                "eads.usaid.gov, the USAID Data Services site, from copies captured before January 20, 2025: 44 pages.",
                "",
            ),
            (
                "partners",
                "USAID Development Partners Resources, Rebuilt",
                "partners.usaid.gov, a USAID site of resources for development partners, from copies captured before January 20, 2025: 13 pages.",
                "",
            ),
            (
                "action",
                "FWD campaign, Rebuilt",
                "action.usaid.gov, USAID’s FWD campaign on the 2011 Horn of Africa famine, from copies captured before January 20, 2025: 15 pages.",
                "",
            ),
            (
                "mrr",
                "Microenterprise Results Reporting, Rebuilt",
                "mrr.usaid.gov, USAID’s Microenterprise Results Reporting site, from copies captured before January 20, 2025: 10 pages.",
                "",
            ),
            (
                "tcb",
                "Trade Capacity Building database, Rebuilt",
                "tcb.usaid.gov, the database of U.S. government trade-related assistance, from copies captured before January 20, 2025: 13 pages.",
                "",
            ),
            (
                "hawkeye-info",
                "AfricaLink, Rebuilt",
                "hawkeye.info.usaid.gov, an early USAID host that carried the AfricaLink database, from copies captured before January 20, 2025: 12 pages.",
                "",
            ),
            (
                "panama",
                "USAID/Panama, Rebuilt",
                "panama.usaid.gov, the website of USAID’s mission in Panama, from copies captured before January 20, 2025: 18 pages.",
                "",
            ),
            (
                "cdie",
                "CDIE statistics, Rebuilt",
                "cdie.usaid.gov, statistics pages of USAID’s Center for Development Information and Evaluation, from copies captured before January 20, 2025: 13 pages.",
                "",
            ),
            (
                "commons",
                "Global Development Commons, Rebuilt",
                "commons.usaid.gov, USAID’s Global Development Commons, from copies captured before January 20, 2025: 10 pages.",
                "",
            ),
            (
                "java",
                "Telling Our Story, Rebuilt",
                "java.usaid.gov, USAID’s Telling Our Story site, from copies captured before January 20, 2025: 8 pages.",
                "",
            ),
            (
                "universityengagement",
                "University Engagement, Rebuilt",
                "universityengagement.usaid.gov, USAID’s university engagement site, from copies captured before January 20, 2025: 7 pages.",
                "",
            ),
            (
                "portfolio",
                "USAID project search, Rebuilt",
                "portfolio.usaid.gov, USAID’s search of its projects, from copies captured before January 20, 2025: 3 pages.",
                "",
            ),
            (
                "mfwd",
                "FWD mobile site, Rebuilt",
                "mfwd.usaid.gov, the mobile version of USAID’s FWD campaign, from copies captured before January 20, 2025: 6 pages.",
                "",
            ),
            (
                "extranet",
                "USAID web services extranet, Rebuilt",
                "extranet.usaid.gov, a USAID extranet of web services and how-to pages, 2003 and 2004, from copies captured before January 20, 2025: 17 pages.",
                "",
            ),
            (
                "trainetweb",
                "TraiNet (trainetweb), Rebuilt",
                "trainetweb.usaid.gov, the front pages of TraiNet, USAID’s participant training system, from copies captured before January 20, 2025: 1 page.",
                "",
            ),
            (
                "trainet-vcs",
                "TraiNet-VCS, Rebuilt",
                "trainet-vcs.usaid.gov, the front pages of TraiNet-VCS, USAID’s visa compliance system for trainees, from copies captured before January 20, 2025: 1 page.",
                "",
            ),
            (
                "sbmart",
                "SB-MART, Rebuilt",
                "sbmart.usaid.gov, the Small Business Market and Research Tool, from copies captured before December 31, 2022: 5 pages.",
                "",
            ),
            (
                "bloguat",
                "USAID Impact blog (test copy), Rebuilt",
                "bloguat.usaid.gov, a test copy of the USAID Impact blog, from copies captured before January 20, 2025: 606 pages.",
                "",
            ),
            (
                "uatweb-2021",
                "USAID.gov 2021 redesign (test copy), Rebuilt",
                "uatweb-2021.usaid.gov, a test copy of the 2021 redesign of www.usaid.gov, from copies captured before January 20, 2025: 435 pages.",
                "",
            ),
            (
                "www-2021",
                "USAID.gov 2021 redesign (staging copy), Rebuilt",
                "www-2021.usaid.gov, a staging copy of the 2021 redesign of www.usaid.gov, from copies captured before January 20, 2025: 63 pages.",
                "",
            ),
            (
                "2017-2020-uat",
                "2017 to 2020 archive (test copy), Rebuilt",
                "2017-2020-uat.usaid.gov, a test copy of the 2017 to 2020 archive of usaid.gov, from copies captured before January 20, 2025: 122 pages.",
                "",
            ),
            (
                "2012-2017-uat",
                "2012 to 2017 archive (test copy), Rebuilt",
                "2012-2017-uat.usaid.gov, a test copy of the 2012 to 2017 archive of usaid.gov, from copies captured before January 20, 2025: 22 pages.",
                "",
            ),
            (
                "ideadev",
                "IDEA (development copy), Rebuilt",
                "ideadev.usaid.gov, a development copy of IDEA, USAID’s economic data site, from copies captured before January 20, 2025: 7 pages.",
                "",
            ),
            (
                "explorerdev",
                "Foreign Aid Explorer (development copy), Rebuilt",
                "explorerdev.usaid.gov, a development copy of Foreign Aid Explorer, from copies captured before January 20, 2025: 9 pages.",
                "",
            ),
            (
                "mrrdev",
                "Microenterprise Results (development copy), Rebuilt",
                "mrrdev.usaid.gov, a development copy of the results reporting site, from copies captured before January 20, 2025: 10 pages.",
                "",
            ),
            (
                "tcbdev",
                "Trade Capacity Building (development copy), Rebuilt",
                "tcbdev.usaid.gov, a development copy of the trade capacity database, from copies captured before January 20, 2025: 13 pages.",
                "",
            ),
            (
                "tcbuat",
                "Trade Capacity Building (test copy), Rebuilt",
                "tcbuat.usaid.gov, a test copy of the trade capacity database, from copies captured before January 20, 2025: 8 pages.",
                "",
            ),
            (
                "eadsdev",
                "USAID Data Services (development copy), Rebuilt",
                "eadsdev.usaid.gov, a development copy of the USAID Data Services site, from copies captured before January 20, 2025: 1 page.",
                "",
            ),
            (
                "gh-usersguide-staging",
                "Global Health Users Guide (staging copy), Rebuilt",
                "gh-usersguide-staging.usaid.gov, a staging copy of the Global Health users guide, from copies captured before January 20, 2025: 5 pages.",
                "",
            ),
            (
                "dectest",
                "DEC (test copy), Rebuilt",
                "dectest.usaid.gov, a test copy of the Development Experience Clearinghouse, from copies captured before January 20, 2025: 2 pages.",
                "",
            ),
            (
                "gaia-info",
                "USAID Gaia, Rebuilt",
                "gaia.info.usaid.gov, USAID’s main website of around 2000, at its gaia.info.usaid.gov address, from copies captured before December 25, 2026: 3,071 pages.",
                "",
            ),
            (
                "namibia",
                "USAID/Namibia, Rebuilt",
                "namibia.usaid.gov, the website of USAID’s mission in Namibia, from copies captured before December 25, 2026: 627 pages.",
                "",
            ),
            (
                "montenegro",
                "USAID/Montenegro, Rebuilt",
                "montenegro.usaid.gov, the website of USAID’s mission in Montenegro, from copies captured before January 1, 2014: 908 pages.",
                "",
            ),
            (
                "libraryguides",
                "USAID Library Guides, Rebuilt",
                "usaidlibraryguides.usaid.gov, the USAID Library’s research guides, from copies captured before December 25, 2026: 409 pages.",
                "",
            ),
            (
                "qesdb",
                "USAID Economic and Social Databases, Rebuilt",
                "qesdb.usaid.gov, USAID’s databases site, with the Greenbook on U.S. overseas loans and grants, from copies captured before November 1, 2007: 66 pages.",
                "",
            ),
            (
                "ethiopia-transition",
                "USAID/Ethiopia (transition site), Rebuilt",
                "ethiopia-transition.usaid.gov, the website of USAID’s mission in Ethiopia at ethiopia-transition.usaid.gov, from copies captured before December 25, 2026: 124 pages.",
                "",
            ),
            (
                "mexico",
                "USAID/Mexico, Rebuilt",
                "mexico.usaid.gov, the website of USAID’s mission in Mexico, from copies captured before December 25, 2026: 114 pages.",
                "",
            ),
            (
                "odw",
                "Operation Day’s Work, Rebuilt",
                "odw.info.usaid.gov, the website of Operation Day’s Work, a USAID youth program, from copies captured before December 25, 2026: 63 pages.",
                "",
            ),
            (
                "wlid",
                "Democracy Fellows Program, Rebuilt",
                "wlid.usaid.gov, the Democracy Fellows Program website run by World Learning, from copies captured before December 25, 2026: 45 pages.",
                "",
            ),
            (
                "evalweb",
                "EvalWeb, Rebuilt",
                "evalweb.usaid.gov, EvalWeb, USAID’s site on evaluation, from copies captured before December 25, 2026: 41 pages.",
                "",
            ),
            (
                "pacificislands",
                "USAID/Pacific Islands, Rebuilt",
                "pacificislands.usaid.gov, the website of USAID’s Pacific Islands mission, from copies captured before December 25, 2026: 36 pages.",
                "",
            ),
            (
                "knowledge",
                "USAID Knowledge Management, Rebuilt",
                "knowledge.usaid.gov, USAID’s Knowledge Management website, from copies captured before December 25, 2026: 83 pages.",
                "",
            ),
            (
                "srilanka",
                "USAID/Sri Lanka, Rebuilt",
                "srilanka.usaid.gov, the website of the USAID mission in Sri Lanka, from copies captured before January 1, 2014: 277 pages.",
                "",
            ),
            (
                "bolivia",
                "USAID/Bolivia, Rebuilt",
                "bolivia.usaid.gov, the website of the USAID mission in Bolivia, from copies captured before January 1, 2014: 166 pages.",
                "",
            ),
            (
                "madagascar",
                "USAID/Madagascar, Rebuilt",
                "madagascar.usaid.gov, the website of the USAID mission in Madagascar, from copies captured before January 1, 2014: 234 pages.",
                "",
            ),
            (
                "peru",
                "USAID/Peru, Rebuilt",
                "peru.usaid.gov, the website of the USAID mission in Peru, from copies captured before January 1, 2014: 146 pages.",
                "",
            ),
            (
                "mali",
                "USAID/Mali, Rebuilt",
                "mali.usaid.gov, the website of the USAID mission in Mali, from copies captured before January 1, 2014: 297 pages.",
                "",
            ),
            (
                "bosnia",
                "USAID/Bosnia and Herzegovina, Rebuilt",
                "bosnia.usaid.gov, the website of the USAID mission in Bosnia and Herzegovina, from copies captured before January 1, 2014: 171 pages.",
                "",
            ),
            (
                "tanzania",
                "USAID/Tanzania, Rebuilt",
                "tanzania.usaid.gov, the website of the USAID mission in Tanzania, from copies captured before January 1, 2014: 149 pages.",
                "",
            ),
            (
                "ghana",
                "USAID/Ghana, Rebuilt",
                "ghana.usaid.gov, the website of the USAID mission in Ghana, from copies captured before January 1, 2014: 72 pages.",
                "",
            ),
            (
                "zambia",
                "USAID/Zambia, Rebuilt",
                "zambia.usaid.gov, the website of the USAID mission in Zambia, from copies captured before January 1, 2014: 116 pages.",
                "",
            ),
            (
                "croatia",
                "USAID/Croatia, Rebuilt",
                "croatia.usaid.gov, the website of the USAID mission in Croatia, from copies captured before January 1, 2009: 197 pages.",
                "",
            ),
            (
                "lebanon",
                "USAID/Lebanon, Rebuilt",
                "lebanon.usaid.gov, the website of the USAID mission in Lebanon, from copies captured before January 1, 2014: 105 pages.",
                "",
            ),
            (
                "uganda",
                "USAID/Uganda, Rebuilt",
                "uganda.usaid.gov, the website of the USAID mission in Uganda, from copies captured before January 1, 2014: 74 pages.",
                "",
            ),
            (
                "rwanda",
                "USAID/Rwanda, Rebuilt",
                "rwanda.usaid.gov, the website of the USAID mission in Rwanda, from copies captured before May 1, 2008: 29 pages.",
                "",
            ),
            (
                "rcsa",
                "USAID Regional Center for Southern Africa, Rebuilt",
                "rcsa.usaid.gov, the website of USAID’s Regional Center for Southern Africa, from copies captured before January 1, 2014: 329 pages.",
                "",
            ),
            (
                "projects-albania",
                "USAID/Albania Projects, Rebuilt",
                "projects-albania.usaid.gov, USAID/Albania’s projects website, from copies captured before January 1, 2014: 175 pages.",
                "",
            ),
            (
                "frontiers",
                "Frontiers in Development, Rebuilt",
                "frontiers.usaid.gov, USAID’s Frontiers in Development website, from copies captured before September 1, 2012 (later copies at this address include many main USAID website pages): 69 pages.",
                "",
            ),
            (
                "macedonia",
                "USAID/Macedonia, Rebuilt",
                "macedonia.usaid.gov, the website of the USAID mission in Macedonia, with many reports as PDF files, as the Wayback Machine last saved it (its home page captures from October 20, 2013 on are forwards to other addresses, the first to usaid.gov): 1,007 pages.",
                "",
            ),
            (
                "egypt",
                "USAID/Egypt, Rebuilt",
                "egypt.usaid.gov, the website of the USAID mission in Egypt, as the Wayback Machine saved it in 2011–2013 (its captures from October 26, 2013 show the address forwarding to usaid.gov): 224 pages and 75 documents.",
                "",
            ),
            (
                "elsalvador",
                "USAID/El Salvador, Rebuilt",
                "elsalvador.usaid.gov, the website of the USAID mission in El Salvador, in Spanish and English, as the Wayback Machine saved it up to July 2013 (its captures from March 30, 2014 show the address forwarding to usaid.gov): 3,139 pages and 113 documents.",
                "",
            ),
            (
                "nepal",
                "USAID/Nepal, Rebuilt",
                "nepal.usaid.gov, the website of the USAID mission in Nepal, as the Wayback Machine saved it up to December 2012 (its captures from February 13, 2013 show the address forwarding to usaid.gov): 753 pages and 245 documents.",
                "",
            ),
        ],
    ),
    (
        "documents",
        "Document libraries",
        "The reports, evaluations and environmental reviews USAID published.",
        [
            (
                "dec",
                "DEC: USAID’s Document Library, Rebuilt",
                "USAID’s Development Experience Clearinghouse, offline since February 2025, rebuilt as a searchable catalogue from Wayback Machine material: 313,273 evaluations, reports and studies with their USAID document IDs and titles, 234,891 of them with the file opening from a Wayback Machine copy, and a clear note on each of the rest.",
                "",
            ),
            (
                "ecd",
                "USAID’s Environmental Compliance Database, Rebuilt",
                "The environmental reviews USAID published for the projects it funded, offline since January 2025, rebuilt from Wayback Machine captures: 16,666 catalogued reviews from fiscal years 1974–2025 by bureau and year, 3,068 saved files opening from Wayback Machine copies, and search inside the documents.",
                "",
            ),
        ],
    ),
    (
        "data",
        "Data and dashboards",
        "USAID’s open data, and its dashboards on spending, results and partner countries.",
        [
            (
                "usaid-ddl",
                "USAID’s Development Data Library, Rebuilt",
                "USAID’s open-data catalogue at data.usaid.gov, behind a sign-in page since February 1, 2025, rebuilt from Wayback Machine captures: 2,040 datasets, with 1,152 data tables and 2,652 attached files to download, each marked with what was and was not saved.",
                "",
            ),
            (
                "usaid-results",
                "USAID’s Dollars to Results, Rebuilt",
                "What USAID disbursed in 188 countries in fiscal years 2014 to 2023, and the 28,398 results it reported, by country and sector: results.usaid.gov rebuilt from Wayback Machine captures of the site’s own yearly data files, with its full dataset to download.",
                "",
            ),
            (
                "usaid-roadmaps",
                "USAID’s Country Roadmaps, Rebuilt",
                "USAID’s yearly scores of each partner country’s commitment and capacity, from roadmaps.usaid.gov, rebuilt from Wayback Machine captures: four releases (fiscal years 2022 to 2025, 104 to 119 countries each), every indicator behind the scores, and 3,255 country roadmap PDFs in six languages.",
                "",
            ),
            (
                "usaid-idea",
                "USAID’s IDEA, Rebuilt",
                "USAID’s International Data and Economic Analysis site, idea.usaid.gov, rebuilt from Wayback Machine captures: definitions and sources for 24,658 development indicators, facts on 244 countries, and 431 reports and files. Country values were saved for 7 countries.",
                "",
            ),
        ],
    ),
]

# The search across all rebuilds (search/index.html). For each rebuild: a short name, what its search covers, the
# address of its own search page ({q} = the words), and where the first few matches come from: "json" = the
# rebuild's /search.json, "pagefind" = the static search index a static rebuild ships.
SEARCH = {
    "usaid": ("USAID Website Explorer", "titles and addresses of everything saved from usaid.gov and 428 related sites", "search?q={q}", "json"),
    "usaid-www": ("USAID.gov as of January 19, 2025", "the text of its pages, PDFs and documents", "search?q={q}", "json"),
    "usaid-archives": ("USAID’s 2012–2017 and 2017–2020 websites", "the text of their pages, PDFs and documents", "search?q={q}", "json"),
    "neglecteddiseases": ("NeglectedDiseases.gov", "the text of its pages", "search/?q={q}", "pagefind"),
    "dec": ("Document library (Development Experience Clearinghouse)", "document titles and document IDs", "search?q={q}", "json"),
    "ecd": ("Environmental Compliance Database", "review titles and file numbers", "search?q={q}", "json"),
    "usaid-ddl": ("Development Data Library", "dataset titles, descriptions, keywords and column names", "datasets?q={q}", "json"),
    "usaid-results": ("Dollars to Results", "country and sector names", "countries", "json"),
    "usaid-roadmaps": ("Country Roadmaps", "country and indicator names", "", "json"),
    "usaid-idea": ("IDEA", "country names, report titles and indicator names", "indicators?q={q}", "json"),
    "feedthefuture": ("FeedTheFuture.gov", "the text of its pages", "search/?q={q}", "pagefind"),
    "usaid-blog": ("USAID Impact blog", "the text of its 2,488 posts, 2010 to 2018", "search/?q={q}", "pagefind"),
    "usaid-stories": ("USAID Stories", "the text of its 59 photo and video stories", "search/?q={q}", "pagefind"),
    "pmi": ("PMI.gov", "the text of its pages and stories and the titles of its documents", "search/?q={q}", "pagefind"),
    "workwithusaid": ("WorkwithUSAID.gov", "the text of its pages, FAQs and partner profiles", "_archive/search/?q={q}", "pagefind"),
    "prosperafrica": ("ProsperAfrica.gov", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "childreninadversity": ("ChildrenInAdversity.gov", "the text of its pages, both editions", "_archive/search/?q={q}", "pagefind"),
    "usaidlearninglab": ("USAID Learning Lab", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "edu-links": ("EducationLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "land-links": ("LandLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "resiliencelinks": ("ResilienceLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "urban-links": ("Urban Links", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "advancingnutrition": ("USAID Advancing Nutrition", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "allchildrenreading": ("All Children Reading", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "fsnnetwork": ("FSN Network", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "albania": ("USAID/Albania", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ukraine": ("USAID/Ukraine", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "georgia": ("USAID/Georgia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "moldova": ("USAID/Moldova", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "kenya": ("USAID/Kenya", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "sa": ("USAID/Southern Africa", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "haiti": ("USAID/Haiti", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "philippines": ("USAID/Philippines", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "afghanistan": ("USAID/Afghanistan", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "belarus": ("USAID/Belarus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "partnerships": ("USAID Global Partnerships", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "aidsfree": ("AIDSFree", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "procurement": ("USAID Procurement", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "senegal": ("USAID/Senegal", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "centralasia": ("USAID/Central Asia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "russia": ("USAID/Russia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "indonesia": ("USAID/Indonesia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "romania": ("USAID/Romania", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "brazil": ("USAID/Brazil", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "timor-leste": ("USAID/Timor-Leste", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "bulgaria": ("USAID/Bulgaria", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "colombia": ("USAID/Colombia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "armenia": ("USAID/Armenia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "vietnam": ("USAID/Vietnam", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "eastafrica": ("USAID/East Africa", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "macedonia": ("USAID/Macedonia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "egypt": ("USAID/Egypt", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "elsalvador": ("USAID/El Salvador", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "nepal": ("USAID/Nepal", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "rmportal": ("RMPortal", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "igwg": ("Interagency Gender Working Group", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mcsprogram": ("Maternal and Child Survival Program", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "advancingpartners": ("Advancing Partners & Communities", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "nutritioninnovationlab": ("Nutrition Innovation Lab", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "hciproject": ("Health Care Improvement Portal", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "encapafrica": ("ENCAP Africa", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "frameweb": ("FRAMEweb", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "egateg": ("USAID Economic Growth", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ethiopia": ("USAID/Ethiopia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "transition": ("USAID’s previous website", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "frontiers": ("Frontiers in Development", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "microlinks": ("microLINKS", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "e2aproject": ("E2A: Evidence to Action", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "leafasia": ("USAID LEAF", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidrdw": ("USAID Wildlife Asia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "phrplus": ("PHRplus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "postabortioncare": ("Postabortion Care", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "africairs": ("Africa Indoor Residual Spraying", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "rtachesn": ("Research Technical Assistance Center", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mongolia": ("USAID/Mongolia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "nicaragua": ("USAID/Nicaragua", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "iraq": ("USAID/Iraq", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "paraguay": ("USAID/Paraguay", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ecuador": ("USAID/Ecuador", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "nigeria": ("USAID/Nigeria", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "serbia": ("USAID/Serbia and Montenegro", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "cambodia": ("USAID/Cambodia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "liberia": ("USAID/Liberia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "azerbaijan": ("USAID/Azerbaijan", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "jordan": ("USAID/Jordan", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "jamaica": ("USAID/Jamaica", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "satradehub": ("Southern Africa Trade Hub", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "policyproject": ("The POLICY Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "eatradehub": ("East Africa Trade and Investment Hub", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ehproject": ("Environmental Health Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidlandtenure": ("Land Tenure and Property Rights Portal", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "actntdswest": ("Act to End NTDs | West", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "c-changeprogram": ("C-Change", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "qaproject": ("Quality Assurance Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "srilanka": ("USAID/Sri Lanka", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "bolivia": ("USAID/Bolivia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "madagascar": ("USAID/Madagascar", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "peru": ("USAID/Peru", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mali": ("USAID/Mali", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "bosnia": ("USAID/Bosnia and Herzegovina", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "tanzania": ("USAID/Tanzania", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ghana": ("USAID/Ghana", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "zambia": ("USAID/Zambia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "croatia": ("USAID/Croatia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "lebanon": ("USAID/Lebanon", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "uganda": ("USAID/Uganda", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "rwanda": ("USAID/Rwanda", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "rcsa": ("USAID Regional Center for Southern Africa", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "projects-albania": ("USAID/Albania Projects", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "pvo": ("U.S. PVO Registry", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "trainethelp": ("TraiNet Help", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "africastories": ("USAID in Africa: Success Stories", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "africaphotos": ("USAID in Africa: Photo Library", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ict": ("ICT@USAID", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "forward": ("USAID Forward", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "50th": ("USAID’s 50th Anniversary", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "hurricane": ("USAID Hurricane Relief", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ghiqc": ("USAID Global Health IQCs", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "5thbday": ("Every Child Deserves a 5th Birthday", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "africanstrategies4health": ("African Strategies for Health", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "stoppingassuccess": ("Stopping As Success", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "swpwater": ("Sustainable Water Partnership", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidlea": ("Leer y Aprender", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ccmcentral": ("CCM Central", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "healthcommcapacity": ("Health Communication Capacity Collaborative", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "healthpolicyproject": ("Health Policy Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "respond-project": ("RESPOND Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "iuwashplus": ("IUWASH PLUS", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ingenaes": ("INGENAES", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "meas": ("MEAS", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ipmil": ("IPM Innovation Lab", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "evidenceproject": ("The Evidence Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "sbccimplementationkits": ("SBCC Implementation Kits", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ghfp": ("Global Health Fellows Program", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "globalreadingnetwork": ("Global Reading Network", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidprojectstarter": ("Project Starter", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "bteggplant": ("Insect-Resistant Eggplant Partnership", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "speed-program": ("SPEED Mozambique", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "partneringforinnovation": ("Partnering for Innovation", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ngoconnect": ("NGOConnect", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "globalhealthknowledge": ("Global Health Knowledge Collaborative", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaideasttimor": ("USAID/East Timor", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-eg": ("USAID/Egypt (usaid-eg.org)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-mk": ("USAID/Macedonia (usaid.org.mk)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-ni": ("USAID/Nicaragua (usaid.org.ni)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-ba": ("USAID/Bosnia and Herzegovina (usaid.ba)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-kiev": ("USAID/Ukraine, Moldova and Belarus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-ecoasia": ("ECO-Asia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-ge": ("USAID/Caucasus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-am": ("USAID/Armenia (usaid.am)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidbolivia": ("USAID/Bolivia (usaidbolivia.org.bo)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidethiopia": ("USAID/Ethiopia (usaidethiopia.org)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-sn": ("USAID/Senegal (usaid-sn.org)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidbiz": ("USAID Albania (usaidbiz)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "dbe-usaid": ("Decentralized Basic Education", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidredso": ("USAID/REDSO East Africa", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "flexfund": ("Flexible Fund", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "allianceforresilientcoffee": ("Alliance for Resilient Coffee", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "policylinkglobal": ("Policy LINK", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "populationreports": ("Population Reports", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "wvb-nobojatra": ("Nobo Jatra", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ccrdproject": ("CCRD", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidmomentum": ("USAID MOMENTUM", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "shouhardo": ("SHOUHARDO III", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "westafricatradehub": ("West Africa Trade & Investment Hub", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "capacityproject": ("Capacity Project", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "theliftproject": ("LIFT II", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-acceso": ("USAID-ACCESO", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "gaia-info": ("USAID Gaia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "namibia": ("USAID/Namibia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "montenegro": ("USAID/Montenegro", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "libraryguides": ("USAID Library Guides", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "qesdb": ("USAID Economic and Social Databases", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ethiopia-transition": ("USAID/Ethiopia (transition site)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mexico": ("USAID/Mexico", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "odw": ("Operation Day’s Work", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "wlid": ("Democracy Fellows Program", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "evalweb": ("EvalWeb", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "pacificislands": ("USAID/Pacific Islands", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "fantaproject": ("FANTA", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "fistulacare": ("Fistula Care Plus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "shopsplusproject": ("SHOPS Plus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "thehealthcompass": ("The Health COMpass", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidassist": ("USAID ASSIST", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "sari-energy": ("SARI/Energy", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "oneocean": ("OneOcean", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "prime-ethiopia": ("PRIME Ethiopia", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "lmgforhealth": ("LMG for Health", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "livestocklab": ("Livestock Systems Innovation Lab", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ovcsupport": ("OVC Support", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "hrh2030": ("HRH2030", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-tlp": ("Transformational Leadership Program", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "foodaidquality": ("Food Aid Quality Review", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "knowledge": ("USAID Knowledge Management", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "serbia-montenegro": ("USAID/Serbia and Montenegro", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "gaia": ("USAID Gaia server", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "explorer": ("Foreign Aid Explorer", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "scms": ("Supply Chain Management System", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "origin": ("USAID origin server (policy files)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "map": ("USAID project map", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "staffcare": ("USAID Staff Care", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "pages": ("USAID pages", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "extra": ("USAID Extra", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "eads": ("USAID Data Services", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "partners": ("USAID Development Partners Resources", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "action": ("FWD campaign", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mrr": ("Microenterprise Results Reporting", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "tcb": ("Trade Capacity Building database", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "hawkeye-info": ("AfricaLink", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "panama": ("USAID/Panama", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "cdie": ("CDIE statistics", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "commons": ("Global Development Commons", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "java": ("Telling Our Story", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "universityengagement": ("University Engagement", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "portfolio": ("USAID project search", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mfwd": ("FWD mobile site", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "extranet": ("USAID web services extranet", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "trainetweb": ("TraiNet (trainetweb)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "trainet-vcs": ("TraiNet-VCS", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "sbmart": ("SB-MART", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "bloguat": ("USAID Impact blog (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "uatweb-2021": ("USAID.gov 2021 redesign (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "www-2021": ("USAID.gov 2021 redesign (staging copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "2017-2020-uat": ("2017 to 2020 archive (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "2012-2017-uat": ("2012 to 2017 archive (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "ideadev": ("IDEA (development copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "explorerdev": ("Foreign Aid Explorer (development copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "mrrdev": ("Microenterprise Results (development copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "tcbdev": ("Trade Capacity Building (development copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "tcbuat": ("Trade Capacity Building (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "eadsdev": ("USAID Data Services (development copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "gh-usersguide-staging": ("Global Health Users Guide (staging copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "dectest": ("DEC (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaid-info": ("USAID information server", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "www-origin": ("USAID origin server (www)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "uatweb": ("USAID.gov (test copy)", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "oig": ("USAID Office of Inspector General", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "forums-info": ("USAID discussion forums", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "gemini-info": ("USAID Gemini server", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "library-info": ("USAID Library server", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "healthpolicyplus": ("Health Policy Plus", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "k4health": ("K4Health", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "spring-nutrition": ("SPRING", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "usaidgems": ("USAID GEMS", "the text of its pages", "_archive/search/?q={q}", "pagefind"),

    "agrilinks": ("Agrilinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "biodiversitylinks": ("BiodiversityLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "climatelinks": ("Climatelinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "drglinks": ("DRGLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "genderlinks": ("GenderLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "globalwaters": ("Globalwaters.org", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "healthmarketlinks": ("HealthMarketLinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),
    "marketlinks": ("Marketlinks", "the text of its pages", "_archive/search/?q={q}", "pagefind"),

}
# Searches that look inside the files as well; offered as extra links under that rebuild's matches.
INSIDE = {"dec": "search?in=text&q={q}", "ecd": "search?in=text&q={q}"}

# Rebuilds that are built but not yet live at their address stay off the page, the search and the About list until they
# answer. Take a name out of this set when its site is deployed.
PENDING = set()
GROUPS = [(gid, gt, gd, [i for i in items if i[0] not in PENDING]) for gid, gt, gd, items in GROUPS]
_N = sum(len(items) for _, _, _, items in GROUPS)
if _N != _C["sites"]:
    print(f"WARNING: the PDF figures cover {_C['sites']} sites but the page lists {_N}: load the new sites' PDFs, "
          f"then run tools/counts.py --sites {_N}")
_MENU = os.path.join(HERE, "..", ".menu")
with open(_MENU, encoding="utf-8") as f:
    _menu = f.read()
_menu_new = re.sub(r"\t\d+ of USAID", f"\t{_N} of USAID", _menu, count=1)
if _menu_new != _menu:
    with open(_MENU, "w", encoding="utf-8") as f:
        f.write(_menu_new)
    print(f"WARNING: .menu now says {_N}; copy it to waybacklabs tiles/usaid-rebuilt.menu (the deploy stops if they differ)")
DESC = (
    f"{number_words(_N).capitalize()} of USAID’s websites, document libraries and data dashboards, no longer online as they were "
    "(most taken offline or retired between 2023 and 2025, some replaced years earlier), rebuilt from the pages and files the Wayback Machine saved."
)

# One line and one size figure per rebuild, for the compact list on the front page (numbers as in GROUPS above).
SHORT = {
    "usaid": ("USAID Website Explorer", "Everything saved from usaid.gov and 428 related sites", "4.25 million items"),
    "usaid-www": ("USAID.gov, Jan 19, 2025", "The main site as it stood the day before the inauguration", "151,000 pages"),
    "usaid-archives": ("2012–2017 and 2017–2020 sites", "USAID’s two frozen editions of usaid.gov", "48,500 pages"),
    "neglecteddiseases": ("NeglectedDiseases.gov", "The Neglected Tropical Disease Program site", "645 pages"),
    "dec": ("Document library (DEC)", "Evaluations, reports and studies, with files", "313,273 documents"),
    "ecd": ("Environmental Compliance Database", "Environmental reviews of funded projects", "16,666 reviews"),
    "usaid-ddl": ("Development Data Library", "Open-data catalogue with data tables", "2,040 datasets"),
    "usaid-results": ("Dollars to Results", "Spending and reported results, FY 2014–2023", "188 countries"),
    "usaid-roadmaps": ("Country Roadmaps", "Country commitment and capacity scores", "3,255 PDFs"),
    "usaid-idea": ("IDEA", "Development indicators, countries and reports", "24,658 indicators"),
    "feedthefuture": ("FeedTheFuture.gov", "The food security initiative’s website, with its documents", "2,050 pages"),
    "usaid-blog": ("USAID Impact blog", "Posts by staff and partners, 2010–2018", "2,488 posts"),
    "usaid-stories": ("USAID Stories", "Photo and video stories, 2015–2021", "59 stories"),
    "pmi": ("PMI.gov", "The President’s Malaria Initiative website, with its documents", "1,532 pages"),
    "workwithusaid": ("WorkwithUSAID.gov", "USAID’s partnering resource hub, with FAQs and partner profiles", "931 pages"),
    "prosperafrica": ("ProsperAfrica.gov", "The U.S.–Africa trade and investment initiative’s website", "474 pages"),
    "childreninadversity": ("ChildrenInAdversity.gov", "The children-in-adversity strategy website, both editions", "394 pages"),
    "usaidlearninglab": ("USAID Learning Lab", "Collaborating, learning and adapting; monitoring; evaluation", "6,558 pages"),
    "edu-links": ("EducationLinks", "Resources for designing and managing education programs", "4,315 pages"),
    "land-links": ("LandLinks", "Land tenure and property rights: country profiles, projects, publications", "3,904 pages"),
    "resiliencelinks": ("ResilienceLinks", "Resilience resources, events and training", "1,357 pages"),
    "urban-links": ("Urban Links", "USAID’s work in cities: projects, resources, news", "2,103 pages"),
    "advancingnutrition": ("USAID Advancing Nutrition", "Nutrition project archive: resources, news, countries", "3,982 pages"),
    "allchildrenreading": ("All Children Reading", "Reading innovation: solutions, guides and research", "896 pages"),
    "fsnnetwork": ("FSN Network", "Food security and nutrition resource library and events", "5,966 pages"),
    "albania": ("USAID/Albania", "The USAID mission’s website, in Albanian and English", "2,474 pages"),
    "ukraine": ("USAID/Ukraine", "The USAID mission’s website, in Ukrainian and English", "13,555 pages"),
    "georgia": ("USAID/Georgia", "The USAID mission’s website, in Georgian and English", "7,025 pages"),
    "moldova": ("USAID/Moldova", "The USAID mission’s website", "13,282 pages"),
    "kenya": ("USAID/Kenya", "The USAID mission’s website, with program and project pages", "9,543 pages"),
    "sa": ("USAID/Southern Africa", "The USAID missions’ website for Southern Africa and South Africa", "46,136 pages"),
    "haiti": ("USAID/Haiti", "The USAID mission’s website, with many reports", "6,280 pages"),
    "philippines": ("USAID/Philippines", "The USAID mission’s website", "4,511 pages"),
    "afghanistan": ("USAID/Afghanistan", "The USAID mission’s website", "3,383 pages"),
    "belarus": ("USAID/Belarus", "The USAID mission’s website", "24,849 pages"),
    "partnerships": ("USAID Global Partnerships", "The partnerships database website", "6,098 pages"),
    "aidsfree": ("AIDSFree", "HIV resources and guidance from the AIDSFree project", "4,725 pages"),
    "procurement": ("USAID Procurement", "Procurement announcements and discussion forums", "7,276 pages"),
    "senegal": ("USAID/Senegal", "The USAID mission’s website", "3,741 pages"),
    "centralasia": ("USAID/Central Asia", "The USAID mission’s website in English and Russian, with many reports", "2,361 pages"),
    "russia": ("USAID/Russia", "The USAID mission’s website in English and Russian", "2,475 pages"),
    "indonesia": ("USAID/Indonesia", "The USAID mission’s website with reports as PDF files", "1,424 pages"),
    "romania": ("USAID/Romania", "The USAID mission’s website", "1,625 pages"),
    "brazil": ("USAID/Brazil", "The USAID mission’s website", "1,577 pages"),
    "timor-leste": ("USAID/Timor-Leste", "The USAID mission’s website", "2,189 pages"),
    "bulgaria": ("USAID/Bulgaria", "The USAID mission’s website", "1,199 pages"),
    "colombia": ("USAID/Colombia", "The USAID mission’s website", "1,192 pages"),
    "armenia": ("USAID/Armenia", "The USAID mission’s website", "1,270 pages"),
    "vietnam": ("USAID/Vietnam", "The USAID mission’s website", "1,666 pages"),
    "eastafrica": ("USAID/East Africa", "The USAID mission’s website with reports as PDF files", "842 pages"),
    "macedonia": ("USAID/Macedonia", "The USAID mission’s website with many reports as PDF files", "1,007 pages"),
    "egypt": ("USAID/Egypt", "The USAID mission’s website", "224 pages"),
    "elsalvador": ("USAID/El Salvador", "The USAID mission’s website in Spanish and English", "3,139 pages"),
    "nepal": ("USAID/Nepal", "The USAID mission’s website", "753 pages"),
    "rmportal": ("RMPortal", "The USAID natural resources portal", "10,157 pages"),
    "igwg": ("Interagency Gender Working Group", "Gender equity and health resources", "3,322 pages"),
    "mcsprogram": ("Maternal and Child Survival Program", "The maternal and child health program’s website", "1,494 pages"),
    "advancingpartners": ("Advancing Partners & Communities", "Community health project archive", "1,283 pages"),
    "nutritioninnovationlab": ("Nutrition Innovation Lab", "Feed the Future nutrition research", "1,538 pages"),
    "hciproject": ("Health Care Improvement Portal", "Health care improvement methods and reports", "589 pages"),
    "encapafrica": ("ENCAP Africa", "Environmental compliance training for Africa", "242 pages"),
    "frameweb": ("FRAMEweb", "Natural resource management network", "1,839 pages"),
    "egateg": ("USAID Economic Growth", "Economic growth and trade resource website", "2,381 pages"),
    "ethiopia": ("USAID/Ethiopia", "The USAID mission’s website", "554 pages"),
    "transition": ("USAID’s previous website", "USAID’s archive of its old website", "3,267 pages"),
    "frontiers": ("Frontiers in Development", "A USAID publication and event site", "69 pages"),
    "microlinks": ("microLINKS", "Microenterprise development knowledge site", "4,074 pages"),
    "e2aproject": ("E2A: Evidence to Action", "Family planning and reproductive health project", "709 pages"),
    "leafasia": ("USAID LEAF", "Forest emissions program in Asia", "886 pages"),
    "usaidrdw": ("USAID Wildlife Asia", "Reducing demand for wildlife", "656 pages"),
    "phrplus": ("PHRplus", "Health sector reform project", "208 pages"),
    "postabortioncare": ("Postabortion Care", "Resource website on postabortion care", "120 pages"),
    "africairs": ("Africa Indoor Residual Spraying", "Malaria vector control project", "304 pages"),
    "rtachesn": ("Research Technical Assistance Center", "Research support for USAID", "409 pages"),
    "mongolia": ("USAID/Mongolia", "The USAID mission’s website", "218 pages"),
    "nicaragua": ("USAID/Nicaragua", "The USAID mission’s website", "222 pages"),
    "iraq": ("USAID/Iraq", "The USAID mission’s website", "380 pages"),
    "paraguay": ("USAID/Paraguay", "The USAID mission’s website", "616 pages"),
    "ecuador": ("USAID/Ecuador", "The USAID mission’s website", "484 pages"),
    "nigeria": ("USAID/Nigeria", "The USAID mission’s website", "351 pages"),
    "serbia": ("USAID/Serbia and Montenegro", "The USAID mission’s website", "994 pages"),
    "cambodia": ("USAID/Cambodia", "The USAID mission’s website", "280 pages"),
    "liberia": ("USAID/Liberia", "The USAID mission’s website", "320 pages"),
    "azerbaijan": ("USAID/Azerbaijan", "The USAID mission’s website", "172 pages"),
    "jordan": ("USAID/Jordan", "The USAID mission’s website", "592 pages"),
    "jamaica": ("USAID/Jamaica", "The USAID mission’s website", "236 pages"),
    "satradehub": ("Southern Africa Trade Hub", "USAID trade and investment hub", "1,414 pages"),
    "policyproject": ("The POLICY Project", "Population, HIV and health policy", "1,120 pages"),
    "eatradehub": ("East Africa Trade and Investment Hub", "USAID trade and investment hub", "1,732 pages"),
    "ehproject": ("Environmental Health Project", "Environmental Health at USAID", "349 pages"),
    "usaidlandtenure": ("Land Tenure and Property Rights Portal", "Land tenure and property rights", "941 pages"),
    "actntdswest": ("Act to End NTDs | West", "Neglected tropical diseases program", "221 pages"),
    "c-changeprogram": ("C-Change", "Communication for behavior change", "462 pages"),
    "qaproject": ("Quality Assurance Project", "Health care quality", "326 pages"),
    "srilanka": ("USAID/Sri Lanka", "The USAID mission’s website", "277 pages"),
    "bolivia": ("USAID/Bolivia", "The USAID mission’s website", "166 pages"),
    "madagascar": ("USAID/Madagascar", "The USAID mission’s website", "234 pages"),
    "peru": ("USAID/Peru", "The USAID mission’s website", "146 pages"),
    "mali": ("USAID/Mali", "The USAID mission’s website", "297 pages"),
    "bosnia": ("USAID/Bosnia and Herzegovina", "The USAID mission’s website", "171 pages"),
    "tanzania": ("USAID/Tanzania", "The USAID mission’s website", "149 pages"),
    "ghana": ("USAID/Ghana", "The USAID mission’s website", "72 pages"),
    "zambia": ("USAID/Zambia", "The USAID mission’s website", "116 pages"),
    "croatia": ("USAID/Croatia", "The USAID mission’s website", "197 pages"),
    "lebanon": ("USAID/Lebanon", "The USAID mission’s website", "105 pages"),
    "uganda": ("USAID/Uganda", "The USAID mission’s website", "74 pages"),
    "rwanda": ("USAID/Rwanda", "The USAID mission’s website", "29 pages"),
    "rcsa": ("USAID Regional Center for Southern Africa", "The USAID mission’s website", "329 pages"),
    "projects-albania": ("USAID/Albania Projects", "The USAID mission’s website", "175 pages"),
    "pvo": ("U.S. PVO Registry", "Registry of private voluntary organizations", "65 pages"),
    "trainethelp": ("TraiNet Help", "Participant training system support", "1,197 pages"),
    "africastories": ("USAID in Africa: Success Stories", "Success stories from Africa", "725 pages"),
    "africaphotos": ("USAID in Africa: Photo Library", "Photographs from Africa", "43 pages"),
    "ict": ("ICT@USAID", "Information technology for development", "782 pages"),
    "forward": ("USAID Forward", "USAID reform program", "45 pages"),
    "50th": ("USAID’s 50th Anniversary", "USAID’s 50th anniversary", "102 pages"),
    "hurricane": ("USAID Hurricane Relief", "Hurricane relief and reconstruction", "97 pages"),
    "ghiqc": ("USAID Global Health IQCs", "Global health contracting", "72 pages"),
    "5thbday": ("Every Child Deserves a 5th Birthday", "Child survival campaign", "127 pages"),
    "africanstrategies4health": ("African Strategies for Health", "Health project in Africa", "322 pages"),
    "stoppingassuccess": ("Stopping As Success", "Locally led development transitions", "110 pages"),
    "swpwater": ("Sustainable Water Partnership", "Water security project", "252 pages"),
    "usaidlea": ("Leer y Aprender", "Reading project in Central America", "250 pages"),
    "ccmcentral": ("CCM Central", "Community case management of child illness", "1,034 pages"),
    "healthcommcapacity": ("Health Communication Capacity Collaborative", "Health communication project", "2,447 pages"),
    "healthpolicyproject": ("Health Policy Project", "Health policy project", "993 pages"),
    "respond-project": ("RESPOND Project", "Family planning project", "298 pages"),
    "iuwashplus": ("IUWASH PLUS", "Water and sanitation project in Indonesia", "1,182 pages"),
    "ingenaes": ("INGENAES", "Gender and nutrition in farm advice", "129 pages"),
    "meas": ("MEAS", "Agricultural advisory services", "48 pages"),
    "ipmil": ("IPM Innovation Lab", "Pest management research", "64 pages"),
    "evidenceproject": ("The Evidence Project", "Family planning research", "329 pages"),
    "sbccimplementationkits": ("SBCC Implementation Kits", "Behavior change communication toolkits", "1,185 pages"),
    "ghfp": ("Global Health Fellows Program", "Global health fellowships", "107 pages"),
    "globalreadingnetwork": ("Global Reading Network", "Early grade reading network", "1,847 pages"),
    "usaidprojectstarter": ("Project Starter", "Project design toolkits", "328 pages"),
    "bteggplant": ("Insect-Resistant Eggplant Partnership", "Insect-resistant eggplant research", "342 pages"),
    "speed-program": ("SPEED Mozambique", "Business environment program in Mozambique", "2,239 pages"),
    "partneringforinnovation": ("Partnering for Innovation", "Agricultural technology partnerships", "210 pages"),
    "ngoconnect": ("NGOConnect", "Resources for civil society organizations", "2,246 pages"),
    "globalhealthknowledge": ("Global Health Knowledge Collaborative", "Global health knowledge sharing", "353 pages"),
    "usaideasttimor": ("USAID/East Timor", "The USAID mission’s website", "176 pages"),
    "usaid-eg": ("USAID/Egypt (usaid-eg.org)", "The USAID mission’s website", "1,756 pages"),
    "usaid-mk": ("USAID/Macedonia (usaid.org.mk)", "The USAID mission’s website", "549 pages"),
    "usaid-ni": ("USAID/Nicaragua (usaid.org.ni)", "The USAID mission’s website", "387 pages"),
    "usaid-ba": ("USAID/Bosnia and Herzegovina (usaid.ba)", "The USAID mission’s website", "683 pages"),
    "usaid-kiev": ("USAID/Ukraine, Moldova and Belarus", "The USAID mission’s website", "1,616 pages"),
    "usaid-ecoasia": ("ECO-Asia", "Regional environment program in Asia", "116 pages"),
    "usaid-ge": ("USAID/Caucasus", "The USAID mission’s website", "55 pages"),
    "usaid-am": ("USAID/Armenia (usaid.am)", "The USAID mission’s website", "56 pages"),
    "usaidbolivia": ("USAID/Bolivia (usaidbolivia.org.bo)", "The USAID mission’s website", "48 pages"),
    "usaidethiopia": ("USAID/Ethiopia (usaidethiopia.org)", "The USAID mission’s website", "133 pages"),
    "usaid-sn": ("USAID/Senegal (usaid-sn.org)", "The USAID mission’s website", "139 pages"),
    "usaidbiz": ("USAID Albania (usaidbiz)", "The USAID mission’s website", "115 pages"),
    "dbe-usaid": ("Decentralized Basic Education", "Basic education project in Indonesia", "1,402 pages"),
    "usaidredso": ("USAID/REDSO East Africa", "The USAID mission’s website", "63 pages"),
    "flexfund": ("Flexible Fund", "Family planning grants fund", "32 pages"),
    "allianceforresilientcoffee": ("Alliance for Resilient Coffee", "Coffee farming alliance", "33 pages"),
    "policylinkglobal": ("Policy LINK", "Food security policy project", "88 pages"),
    "populationreports": ("Population Reports", "Public health journal", "36 pages"),
    "wvb-nobojatra": ("Nobo Jatra", "Food security activity in Bangladesh", "231 pages"),
    "ccrdproject": ("CCRD", "Climate change resilience project", "166 pages"),
    "usaidmomentum": ("USAID MOMENTUM", "Maternal and child health projects", "2,821 pages"),
    "shouhardo": ("SHOUHARDO III", "Food security activity in Bangladesh", "519 pages"),
    "westafricatradehub": ("West Africa Trade & Investment Hub", "Trade and investment in West Africa", "946 pages"),
    "capacityproject": ("Capacity Project", "Health workforce project", "1,015 pages"),
    "theliftproject": ("LIFT II", "Livelihoods and HIV project", "161 pages"),
    "usaid-acceso": ("USAID-ACCESO", "Farm project in western Honduras", "31 pages"),
    "gaia-info": ("USAID Gaia", "USAID’s main website of around 2000", "3,071 pages"),
    "namibia": ("USAID/Namibia", "The USAID mission’s website", "627 pages"),
    "montenegro": ("USAID/Montenegro", "The USAID mission’s website", "908 pages"),
    "libraryguides": ("USAID Library Guides", "The USAID Library’s research guides", "409 pages"),
    "qesdb": ("USAID Economic and Social Databases", "Economic data and the Greenbook", "66 pages"),
    "ethiopia-transition": ("USAID/Ethiopia (transition site)", "The USAID mission’s website", "124 pages"),
    "mexico": ("USAID/Mexico", "The USAID mission’s website", "114 pages"),
    "odw": ("Operation Day’s Work", "Youth program", "63 pages"),
    "wlid": ("Democracy Fellows Program", "Democracy fellowships", "45 pages"),
    "evalweb": ("EvalWeb", "USAID’s site on evaluation", "41 pages"),
    "pacificislands": ("USAID/Pacific Islands", "The USAID mission’s website", "36 pages"),
    "fantaproject": ("FANTA", "Food and nutrition assistance project", "1,412 pages"),
    "fistulacare": ("Fistula Care Plus", "Maternal health project", "936 pages"),
    "shopsplusproject": ("SHOPS Plus", "Private sector health project", "1,615 pages"),
    "thehealthcompass": ("The Health COMpass", "Health communication materials library", "2,749 pages"),
    "usaidassist": ("USAID ASSIST", "Health care improvement project", "1,674 pages"),
    "sari-energy": ("SARI/Energy", "South Asia energy integration", "3,370 pages"),
    "oneocean": ("OneOcean", "Coastal and fisheries management", "1,052 pages"),
    "prime-ethiopia": ("PRIME Ethiopia", "Inclusive markets project in Ethiopia", "191 pages"),
    "lmgforhealth": ("LMG for Health", "Health leadership and management", "1,631 pages"),
    "livestocklab": ("Livestock Systems Innovation Lab", "Livestock research", "194 pages"),
    "ovcsupport": ("OVC Support", "Children affected by HIV and AIDS", "476 pages"),
    "hrh2030": ("HRH2030", "Health workforce program", "958 pages"),
    "usaid-tlp": ("Transformational Leadership Program", "Scholarships and partnerships", "414 pages"),
    "foodaidquality": ("Food Aid Quality Review", "Food aid nutrition research", "307 pages"),
    "knowledge": ("USAID Knowledge Management", "Knowledge management", "83 pages"),
    "serbia-montenegro": ("USAID/Serbia and Montenegro", "The USAID mission’s website", "623 pages"),
    "gaia": ("USAID Gaia server", "An early USAID web server", "1,892 pages"),
    "explorer": ("Foreign Aid Explorer", "U.S. foreign aid data", "154 pages"),
    "scms": ("Supply Chain Management System", "Global health supply chain", "5 pages"),
    "origin": ("USAID origin server (policy files)", "Agency policy files", "1 page"),
    "map": ("USAID project map", "Map of USAID projects", "3 pages"),
    "staffcare": ("USAID Staff Care", "Staff support program", "17 pages"),
    "pages": ("USAID pages", "Small sites and reports", "1 page"),
    "extra": ("USAID Extra", "Partner training material", "40 pages"),
    "eads": ("USAID Data Services", "Data services", "44 pages"),
    "partners": ("USAID Development Partners Resources", "Resources for development partners", "13 pages"),
    "action": ("FWD campaign", "Horn of Africa famine campaign", "15 pages"),
    "mrr": ("Microenterprise Results Reporting", "Microenterprise results", "10 pages"),
    "tcb": ("Trade Capacity Building database", "Trade assistance data", "13 pages"),
    "hawkeye-info": ("AfricaLink", "Early Africa information database", "12 pages"),
    "panama": ("USAID/Panama", "The USAID mission’s website", "18 pages"),
    "cdie": ("CDIE statistics", "Development statistics", "13 pages"),
    "commons": ("Global Development Commons", "Global Development Commons", "10 pages"),
    "java": ("Telling Our Story", "Telling Our Story", "8 pages"),
    "universityengagement": ("University Engagement", "Work with universities", "7 pages"),
    "portfolio": ("USAID project search", "Project search", "3 pages"),
    "mfwd": ("FWD mobile site", "Mobile famine campaign site", "6 pages"),
    "extranet": ("USAID web services extranet", "Web services and how-to pages", "17 pages"),
    "trainetweb": ("TraiNet (trainetweb)", "Participant training system", "1 page"),
    "trainet-vcs": ("TraiNet-VCS", "Trainee visa system", "1 page"),
    "sbmart": ("SB-MART", "Small business research tool", "5 pages"),
    "bloguat": ("USAID Impact blog (test copy)", "Test copy of the agency blog", "606 pages"),
    "uatweb-2021": ("USAID.gov 2021 redesign (test copy)", "Test copy of a redesign", "435 pages"),
    "www-2021": ("USAID.gov 2021 redesign (staging copy)", "Staging copy of a redesign", "63 pages"),
    "2017-2020-uat": ("2017 to 2020 archive (test copy)", "Test copy of an archive", "122 pages"),
    "2012-2017-uat": ("2012 to 2017 archive (test copy)", "Test copy of an archive", "22 pages"),
    "ideadev": ("IDEA (development copy)", "Development copy of an economic data site", "7 pages"),
    "explorerdev": ("Foreign Aid Explorer (development copy)", "Development copy of the aid data site", "9 pages"),
    "mrrdev": ("Microenterprise Results (development copy)", "Development copy of results reporting", "10 pages"),
    "tcbdev": ("Trade Capacity Building (development copy)", "Development copy of trade data", "13 pages"),
    "tcbuat": ("Trade Capacity Building (test copy)", "Test copy of trade data", "8 pages"),
    "eadsdev": ("USAID Data Services (development copy)", "Development copy of data services", "1 page"),
    "gh-usersguide-staging": ("Global Health Users Guide (staging copy)", "Staging copy of a health guide", "5 pages"),
    "dectest": ("DEC (test copy)", "Test copy of the DEC", "2 pages"),
    "usaid-info": ("USAID information server", "An early USAID web server", "4,937 pages"),
    "www-origin": ("USAID origin server (www)", "A server behind the main website", "4,023 pages"),
    "uatweb": ("USAID.gov (test copy)", "Test copy of the main website", "4,365 pages"),
    "oig": ("USAID Office of Inspector General", "The agency’s Inspector General", "13,629 pages"),
    "forums-info": ("USAID discussion forums", "Discussion and procurement boards", "76 pages"),
    "gemini-info": ("USAID Gemini server", "Application server", "37 pages"),
    "library-info": ("USAID Library server", "The USAID Library", "5 pages"),
    "healthpolicyplus": ("Health Policy Plus", "Health policy project publications and news", "463 pages"),
    "k4health": ("K4Health", "Health knowledge toolkits, blog and resources", "13,345 pages"),
    "spring-nutrition": ("SPRING", "Nutrition project archive: publications and countries", "3,621 pages"),
    "usaidgems": ("USAID GEMS", "Environmental compliance guidance and sector guidelines", "163 pages"),

    "agrilinks": ("Agrilinks", "Food security and agricultural development community", "9,784 pages"),
    "biodiversitylinks": ("BiodiversityLinks", "Biodiversity conservation library, projects and stories", "5,581 pages"),
    "climatelinks": ("Climatelinks", "Climate and development knowledge portal", "13,001 pages"),
    "drglinks": ("DRGLinks", "Democracy, human rights and governance", "844 pages"),
    "genderlinks": ("GenderLinks", "Gender equality resources, updates and events", "395 pages"),
    "globalwaters": ("Globalwaters.org", "Water, sanitation and hygiene knowledge portal", "7,997 pages"),
    "healthmarketlinks": ("HealthMarketLinks", "Health market development learning", "221 pages"),
    "marketlinks": ("Marketlinks", "Market systems development blog, library and events", "6,138 pages"),

}

CSS = """
:root{--f:"Source Sans Pro Web","Source Sans 3","Source Sans Pro","Helvetica Neue",Helvetica,Roboto,Arial,sans-serif;--ink:#212721;--mut:#565c65;--bg:#fff;--card:#fff;--tint:#eff3fa;--rule:#d3dae6;--bar:#002f6c;--red:#ba0c2f;--wine:#651d32;--acc:#0067b9;--acc2:#002f6c;--btn:#002f6c;--gov:#ebebeb;--badge:#fde9c8;--badgeink:#6b3d00}
@media (prefers-color-scheme:dark){:root{--ink:#e9ecf2;--mut:#aab4c5;--bg:#0c1322;--card:#151f35;--tint:#111b30;--rule:#2b3854;--red:#e0405f;--wine:#f6c9d3;--acc:#8ec2ff;--acc2:#c6e0ff;--btn:#1d5fbd;--gov:#1a2233;--badge:#4a3613;--badgeink:#fde3b6}}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 var(--f)}
a{color:var(--acc)}a:hover{color:var(--acc2)}
a:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.vh{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:8px;background:#fff;color:#000;padding:6px 10px;z-index:30}
.wrap{max-width:1240px;margin:0 auto;padding:0 16px}
.pg{padding-top:26px}
header.bar{background:var(--bar);color:#fff;border-bottom:4px solid var(--red)}
body.home header.bar{border-bottom:0}
.notgov{background:var(--gov);color:var(--ink);font:14px/1.35 var(--f)}
.notgov .wrap{padding-top:5px;padding-bottom:5px}
header.bar .row{display:flex;align-items:center;gap:6px 14px;padding-top:10px;padding-bottom:10px;flex-wrap:wrap}
header.bar img{width:38px;height:38px;display:block}
header.bar .name{color:#fff;text-decoration:none;font:700 22px/1.2 var(--f);letter-spacing:.01em;margin:0}
body.home header.bar .name{font:300 clamp(30px,4.4vw,40px)/1.1 var(--f);letter-spacing:0}body.home header.bar img{width:44px;height:44px}body.home header.bar .row{padding-top:12px}
header.bar nav{margin-left:auto;display:flex;flex-wrap:wrap;gap:2px 24px;font:600 17px/1.3 var(--f)}
header.bar nav a{color:#fff;text-decoration:none;padding:5px 0 3px;border-bottom:3px solid transparent}
header.bar nav a:hover{border-bottom-color:rgba(255,255,255,.6)}header.bar nav a[aria-current]{border-bottom-color:#fff}
header.bar a:focus-visible,.hero a:focus-visible,footer a:focus-visible{outline-color:#fff}
h1{font-size:clamp(32px,5vw,42px);font-weight:400;line-height:1.12;margin:0 0 14px;color:var(--wine)}
h2{font-size:27px;font-weight:400;line-height:1.2;margin:0 0 6px;color:var(--wine)}
.hero{background:var(--bar);color:#fff;border-bottom:4px solid var(--red)}
.hero .wrap{display:flex;flex-wrap:wrap;gap:14px 56px;align-items:center;padding-top:2px;padding-bottom:20px}
.hero .hl{flex:1 1 520px;min-width:0}
.hero .hs{flex:0 1 470px;min-width:0}
.hero .lede{font-size:18px;line-height:1.45;margin:0;color:#e6edf7;max-width:82ch}
.hero .lede a{color:#fff;font-weight:600;white-space:nowrap}
.prose{max-width:780px;padding:4px 0 20px}
.prose h2{margin-top:30px}
.prose li{margin:0 0 6px}
.note{color:var(--mut);font-size:15px}
.badge-s{display:inline-block;margin-left:6px;background:var(--badge);color:var(--badgeink);font:600 12px var(--f);padding:1px 7px;border-radius:9px;vertical-align:1px}
.count{display:inline-block;white-space:nowrap;vertical-align:middle;font:15px var(--f);color:var(--mut);font-weight:400;margin-left:8px}
form.find{margin:18px 0 6px;max-width:760px;font:16px var(--f)}
form.find>label{display:block;font:600 17px/1.3 var(--f);margin:0 0 6px}
.frow{display:flex;gap:8px;align-items:center}
.frow+.frow{margin-top:8px}
form.find input{flex:1;min-width:0;font:17px var(--f);padding:9px 14px 9px 42px;min-height:44px;border:2px solid var(--bar);border-radius:999px;color:#1b1b1b;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23565c65' stroke-width='2.4' stroke-linecap='round'%3E%3Ccircle cx='10.5' cy='10.5' r='6.5'/%3E%3Cpath d='M15.5 15.5L21 21'/%3E%3C/svg%3E") no-repeat 14px 50%/19px}
form.find .scope{flex:none;font-weight:600;font-size:15px;white-space:nowrap}
form.find select{flex:1;min-width:0;font:15px var(--f);padding:5px 10px;min-height:34px;border:1px solid var(--mut);border-radius:999px;background-color:#fff;color:#1b1b1b}
form.find button{font:700 16px var(--f);letter-spacing:.05em;text-transform:uppercase;padding:0 22px;min-height:44px;border:0;border-radius:999px;background:#ba0c2f;color:#fff;cursor:pointer}
form.find button:hover{background:#8f0a25}
form.find input:focus-visible,form.find select:focus-visible,form.find button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.hero form.find{margin:12px 0 0;max-width:none}
.hero form.find>label{color:#fff}
.hero form.find input{border-color:#fff}
.hero form.find .scope{color:#e6edf7}
.hero form.find input:focus-visible,.hero form.find select:focus-visible,.hero form.find button:focus-visible{outline-color:#fff}
.tipwrap{position:relative;display:flex}
.tip{position:absolute;top:calc(100% + 6px);right:0;z-index:20;box-sizing:border-box;width:min(360px,calc(100vw - 32px));visibility:hidden;padding:10px 12px;border:1px solid var(--mut);border-radius:6px;background:var(--card);color:var(--ink);box-shadow:0 6px 18px rgba(0,0,0,.25);font:400 14px/1.45 var(--f);letter-spacing:0;text-transform:none;text-align:left}
.tipwrap:hover .tip,.tipwrap:focus-within .tip{visibility:visible}.tipwrap.off .tip{visibility:hidden}
.tip::before{content:"";position:absolute;left:0;right:0;bottom:100%;height:8px}
.status{font:16px var(--f);color:var(--mut);margin:14px 0 0;min-height:1.5em}
.hit{border-top:1px solid var(--rule);margin-top:22px;padding-top:18px;max-width:860px}
.hit h2{font-size:23px;margin:0 0 2px}
.hit h2 a{color:var(--acc2)}
.hit .what{font:15px var(--f);color:var(--mut);margin:0 0 10px}
.hit ol{list-style:none;margin:0;padding:0}
.hit li{margin:0 0 12px}
.hit li a{font-size:18px}
.hit .meta{font:15px/1.45 var(--f);color:var(--mut);overflow-wrap:anywhere}
.hit .more{font:600 16px var(--f);margin:4px 0 0}
.hit .more a+a{margin-left:18px}
.none{border-top:1px solid var(--rule);margin-top:26px;padding-top:16px;max-width:860px;font:16px/1.6 var(--f);color:var(--mut)}
.none h2{font-size:18px;font-weight:600;margin:0 0 4px;color:var(--ink)}
.none ul{margin:0;padding-left:20px}
.bbar{background:var(--tint);border-bottom:1px solid var(--rule);font:16px/1.3 var(--f)}
.brow{position:relative;display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding-top:9px;padding-bottom:9px}
.brow h2{font:600 16px/1.3 var(--f);margin:0 2px 0 0;color:var(--ink)}
.mbtn{display:inline-flex;align-items:center;gap:8px;font:600 16px/1.2 var(--f);padding:6px 13px 6px 16px;min-height:38px;border:2px solid var(--btn);border-radius:999px;background:var(--card);color:var(--acc2);cursor:pointer}
.mbtn svg{flex:none;width:12px;height:12px;transition:transform .15s}
.mbtn:hover{background:var(--tint)}
.mbtn[aria-expanded="true"],.mbtn.on,.mbtn.on:hover{background:var(--btn);color:#fff}
.mbtn[aria-expanded="true"] svg{transform:rotate(180deg)}
.ff{display:flex;align-items:center;gap:10px;flex:0 1 318px;min-width:0;margin-left:4px}
.brow input{flex:1;min-width:0;font:16px var(--f);padding:6px 14px;min-height:38px;border:1px solid var(--mut);border-radius:999px;background:var(--card);color:var(--ink)}
.brow input::placeholder{color:var(--mut);opacity:1}
#shown{margin:0 0 0 auto;color:var(--mut);font-weight:600}
#clear{font:600 16px var(--f);padding:4px 6px;min-height:32px;border:0;background:none;color:var(--acc);text-decoration:underline;cursor:pointer}
.bbar button:focus-visible,.bbar input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.panel{position:absolute;left:16px;right:16px;top:100%;z-index:7;background:var(--bar);color:#fff;border-radius:0 0 8px 8px;box-shadow:0 16px 32px rgba(0,16,48,.4);padding:12px 20px 16px;max-height:calc(100vh - 70px);overflow:auto}
.popts{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:1px 12px}
.pall{margin:0 0 6px}
.panel button{display:block;width:100%;text-align:left;font:16px/1.25 var(--f);padding:5px 9px;min-height:30px;border:0;border-radius:4px;background:none;color:#fff;cursor:pointer}
.pall button{display:inline-block;width:auto;font-weight:600}
.panel button:hover{background:rgba(255,255,255,.16);text-decoration:underline}
.panel button[aria-pressed="true"]{background:#fff;color:#002f6c;font-weight:700}
.panel .c{font-size:14px;color:#c5d6ee;margin-left:4px}
.panel button[aria-pressed="true"] .c{color:#33507c}
.panel button:focus-visible{outline:3px solid #fff;outline-offset:1px}
.reg{display:grid;grid-template-columns:170px minmax(0,1fr);gap:2px 14px;padding:7px 0;border-top:1px solid rgba(255,255,255,.25)}
.reg .popts{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
.reg h3{font:700 17px/1.25 var(--f);margin:5px 0 0;color:#fff}
.fmore{margin:14px 0 0;font:16px var(--f);color:var(--mut)}
ul.grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(285px,1fr));gap:10px;margin:16px 0 0}
li.it{position:relative;display:flex;gap:12px;align-items:flex-start;padding:10px;background:var(--card);border:1px solid var(--rule);border-radius:4px;font:15px/1.35 var(--f);transition:border-color .12s,box-shadow .12s}
li.it:hover{border-color:var(--acc);box-shadow:0 3px 12px rgba(0,47,108,.16)}
li.it img{flex:none;width:84px;height:53px;object-fit:cover;object-position:left top;border:1px solid var(--rule);border-radius:2px;background:var(--rule)}
li.it a{font-weight:600;font-size:17px;line-height:1.25;overflow-wrap:anywhere;text-decoration:none}
li.it:hover a,li.it a:hover{text-decoration:underline}
li.it a::after{content:"";position:absolute;inset:0}
li.it .ds{color:var(--ink);margin-top:2px}li.it .sz{color:var(--mut);margin-top:2px}
.frame{margin:36px 0 6px;padding:18px 22px;background:var(--tint);border-left:5px solid var(--red);border-radius:0 4px 4px 0}
.frame h2{font-size:25px;margin:0 0 8px}
.frame p{margin:0 0 10px;max-width:100ch}.frame p:last-child{margin-bottom:0}
footer{background:var(--bar);color:#dce6f5;border-top:4px solid var(--red);margin-top:48px;padding:20px 0 32px;font:15px/1.5 var(--f)}
footer p{margin:0 0 4px}
footer a,footer a:hover{color:#fff}
@media (min-width:721px) and (min-height:520px){html{scroll-padding-top:70px}.bbar{position:sticky;top:0;z-index:6}}
@media (max-width:720px){.hero .lede{font-size:16.5px}.brow h2{flex:1 0 100%}.mbtn{flex:1 1 auto;justify-content:space-between;white-space:nowrap;padding-left:14px;padding-right:11px}
.ff{flex:1 1 200px;margin-left:0}#shown{margin-left:0}
.panel{left:8px;right:8px;padding:10px 12px 14px;max-height:72vh}.reg{grid-template-columns:1fr}.popts{grid-template-columns:repeat(2,minmax(0,1fr))}
header.bar nav{margin-left:0;gap:2px 18px}}
"""


def page(title, body, desc, cur, path, head="", home=False):
    """One page. The front page (home) lays out its own full-width bands; the others sit in one column."""
    t = html.escape(title)
    nav = "".join(
        f'<a href="{h}"{' aria-current="page"' if k == cur else ""}>{n}</a>'
        for k, h, n in (
            ("home", B, "Home"),
            ("sites", B + "websites.html", "Websites"),
            ("documents", LABS + "usaid/library", "Documents"),
            ("files", LABS + "usaid/", "Pages & files"),
            ("press", LABS + "usaid/press", "Press Releases"),
            ("search", B + "search/", "Search"),
            ("about", B + "about.html", "About"),
            ("labs", LABS, "Wayback Labs"),
        )
    )
    # Source Sans Pro, the typeface of usaid.gov (SIL Open Font License; see fonts/OFL.txt).
    faces = "".join(
        f'@font-face{{font-family:"Source Sans Pro Web";font-style:normal;font-weight:{w};font-display:swap;'
        f'src:url("{B}fonts/sourcesanspro-{n}.woff2") format("woff2")}}'
        for w, n in ((300, "light"), (400, "regular"), (600, "semibold"), (700, "bold"))
    )
    preload = "".join(
        f'<link rel="preload" href="{B}fonts/sourcesanspro-{n}.woff2" as="font" type="font/woff2" crossorigin>\n' for n in ("regular", "semibold")
    )
    # On the front page the name in the header is the page's heading.
    name = f'<h1 class="name">{html.escape(TITLE)}</h1>' if home else f'<a class="name" href="{B}">{html.escape(TITLE)}</a>'
    inner = body if home else f'<div class="wrap pg">\n{body}\n</div>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}covers/usaid-www.jpg">
{preload}<style>{faces}{CSS}</style>
{head}</head>
<body{' class="home"' if home else ""}>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
<div class="notgov"><div class="wrap">Not an official USAID or U.S. government website. A Wayback Machine Labs experiment from the Internet Archive.</div></div>
<div class="wrap row">
<a href="https://archive.org/"><img src="{B}img/internet-archive.png" alt="Internet Archive" width="38" height="38"></a>
{name}
<nav aria-label="Site">{nav}</nav>
</div></header>
<main id="main">
{inner}
</main>
<footer><div class="wrap">
<p>A Wayback Machine Labs experiment, Internet Archive; not an official USAID or U.S. government publication.</p>
<p>Every page and file comes from the <a href="https://web.archive.org/">Wayback Machine</a> at the <a href="https://archive.org/">Internet Archive</a>.</p>
<p>See also: <a href="https://wayback-labs.sf.archive.org/">other Wayback Machine Labs experiments</a>.</p>
<p>Feedback? <a href="{MAIL}">Email us</a></p>
<p>Last updated <time datetime="{BUILT_ISO}">{BUILT_TEXT}</time></p>
<!-- explorer-checks:note -->
<p class="explorer-checks-note" style="font-size:clamp(0.8333rem, 0.875em, 1rem);margin:1em 0 0">
  Meets WCAG 2.2 Level AA accessibility (and WCAG 2.1 AA and 2.0 AA), checked
  <time datetime="{A11Y_ISO}">{A11Y_TEXT}</time> by automated tests and manual review.
</p>
<!-- /explorer-checks:note -->
</div></footer>
</body>
</html>
"""


def n_sites():
    n = sum(len(items) for _, _, _, items in GROUPS)
    return number_words(n)


def n_hosts():
    return len(json.load(open(os.path.join(HERE, "hosts.json"), encoding="utf-8")))


def find_form(action, extra):
    """The box that searches every rebuild at once. A plain GET form: the search page reads ?q= from its address.
    The "what to search" menu can instead send the words to the USAID Website Explorer's search inside the PDF text,
    limited to the PDFs the rebuilds hold or list (the Explorer's /inside?set=rebuilt)."""
    inside = LABS + "usaid/inside?set=rebuilt&q="
    return (
        f'<form class="find" id="find" action="{action}" role="search"><label for="q">Search inside all {_N} rebuilt sites</label><div class="frow">'
        f'<input id="q" name="q" type="search" autocomplete="off" placeholder="For example: Kenya malaria"{extra}><span class="tipwrap"><button aria-describedby="pdf-tip">Search</button>'
        f'<span class="tip" role="tooltip" id="pdf-tip">Full-text search reaches inside {PDF_SEARCHABLE} unique PDFs of the {PDF_TOTAL} that {PDF_SITES} of these sites hold or list (counted {PDF_COUNT_DATE}). '
        f'{PDF_GONE} of them are no longer on the live web, and {PDF_UNSURE} could not be checked, mostly because the site refused, failed or did not answer (checked {PDF_CHECKED}).</span></span></div>'
        f'<div class="frow"><label class="scope" for="scope">Look in</label>'
        f'<select id="scope" name="scope"><option value="">Pages, documents and PDFs on the rebuilt sites</option>'
        f'<option value="pdf">Only inside the text of the {PDF_SEARCHABLE} PDFs</option></select></div></form>'
        f'<script>(function(){{var f=document.getElementById("find"),s=document.getElementById("scope"),q=document.getElementById("q"),'
        f'u={json.dumps(inside)};function go(){{var w=q.value.trim();if(w)location.href=u+encodeURIComponent(w)}}'
        f'f.addEventListener("submit",function(e){{if(s.value==="pdf"){{e.preventDefault();go()}}}});'
        f'var p=new URLSearchParams(location.search);if(p.get("scope")==="pdf"){{s.value="pdf";if(p.get("q"))go()}}'
        f'var w=f.querySelector(".tipwrap");document.addEventListener("keydown",function(e){{if(e.key==="Escape")w.classList.add("off")}});'
        f'var t=w.querySelector(".tip");function fit(){{var x=w.getBoundingClientRect().left,m=document.documentElement.clientWidth-16-t.offsetWidth;'
        f't.style.right="auto";t.style.left=Math.max(16,Math.min(x,m))-x+"px"}}fit();addEventListener("resize",fit);'
        f'["mouseenter","focusin"].forEach(function(n){{w.addEventListener(n,function(){{w.classList.remove("off");fit()}})}})}})();</script>'
    )


def sites_for_search():
    """The list search.js works from: the order of this page, with the Website Explorer moved to the end."""
    out = []
    for _, _, _, items in GROUPS:
        for key, _, _, _ in items:
            name, what, own, kind = SEARCH[key]
            d = {"key": key, "name": name, "what": what, "home": f"/{key}/", "own": f"/{key}/{own}" if own else ""}
            if kind == "pagefind":
                d["pagefind"] = f"/{key}/pagefind/pagefind.js"
            else:
                d["json"] = f"/{key}/search.json"
            if key in INSIDE:
                d["inside"] = f"/{key}/{INSIDE[key]}"
            out.append(d)
    # The Explorer lists everything saved from every USAID site, so its matches repeat the other rebuilds': it goes last.
    out.sort(key=lambda d: d["key"] == "usaid")
    return out


def search():
    """search/index.html: one box, answers from every rebuild. The page sits one folder down, so B is '../'."""
    global B
    keep, B = B, "../"
    rows = "".join(
        f'<li><a href="{LABS}{d["key"]}/{SEARCH[d["key"]][2].replace("?q={q}", "")}">{html.escape(d["name"])}</a>: {html.escape(d["what"])}</li>'
        for d in sites_for_search()
    )
    desc = f"Search all {n_sites()} of USAID’s rebuilt websites, document libraries and data dashboards at once."
    body = f"""<div class="prose" style="padding-bottom:0">
<h1>Search all {n_sites()} rebuilt sites</h1>
<p>One search across USAID’s rebuilt websites, document libraries and data dashboards. Each rebuilt site answers with
its own matches: how many it has, and its first five. Follow a site’s link to see all of its matches.</p>
{find_form("./", " autofocus")}
<p class="status" id="status" role="status"></p>
<noscript><p>This search needs JavaScript. Without it, each rebuilt site can still be searched or browsed on its own:</p>
<ul>{rows}</ul></noscript>
</div>
<div id="results"></div>
<div class="prose" style="padding-top:26px">
<h2>What is searched</h2>
<p>Each rebuilt site searches what it holds, so the same words reach different things in each:</p>
<ul>{rows}</ul>
<p>The two document libraries can also search inside their documents; a link under their matches does that.</p>
</div>"""
    out = page(f"Search · {TITLE}", body, desc, "search", "search/", head='<script src="search.js" defer></script>\n')
    B = keep
    return out


def search_js():
    src = open(os.path.join(HERE, "search.js"), encoding="utf-8").read()
    return "const SITES = " + json.dumps(sites_for_search(), ensure_ascii=False, indent=1) + ";\n" + src


# Front-page "browse by topic": which rebuilds belong to each. A rebuild may be in several.
TOPICS = [
    ("health", "Health", "neglecteddiseases pmi healthmarketlinks advancingnutrition healthpolicyplus k4health spring-nutrition aidsfree mcsprogram advancingpartners hciproject e2aproject phrplus postabortioncare africairs policyproject ehproject actntdswest c-changeprogram qaproject africanstrategies4health ccmcentral ghiqc 5thbday healthcommcapacity healthpolicyproject respond-project evidenceproject sbccimplementationkits ghfp globalhealthknowledge usaidmomentum capacityproject theliftproject fistulacare shopsplusproject thehealthcompass usaidassist lmgforhealth ovcsupport hrh2030 populationreports flexfund gh-usersguide-staging scms"),
    ("food", "Food and farming", "feedthefuture agrilinks fsnnetwork advancingnutrition spring-nutrition nutritioninnovationlab ingenaes meas ipmil bteggplant partneringforinnovation policylinkglobal wvb-nobojatra shouhardo fantaproject livestocklab foodaidquality allianceforresilientcoffee usaid-acceso"),
    ("education", "Education", "edu-links allchildrenreading usaidlea trainethelp globalreadingnetwork dbe-usaid usaid-tlp universityengagement"),
    ("environment", "Climate and environment", "climatelinks biodiversitylinks usaidgems ecd rmportal frameweb encapafrica leafasia usaidrdw ccrdproject usaid-ecoasia oneocean sari-energy gemini-info"),
    ("water", "Water", "globalwaters swpwater iuwashplus"),
    ("democracy", "Democracy and governance", "drglinks wlid ngoconnect"),
    ("economy", "Economy and trade", "marketlinks prosperafrica egateg microlinks satradehub eatradehub speed-program westafricatradehub prime-ethiopia tcb tcbdev tcbuat sbmart mrr mrrdev"),
    ("gender", "Gender and children", "genderlinks childreninadversity igwg"),
    ("land", "Land, cities and resilience", "land-links urban-links resiliencelinks usaidlandtenure"),
    ("partners", "Partnering and procurement", "workwithusaid partnerships procurement pvo stoppingassuccess usaidprojectstarter partners forums-info"),
    ("evaluation", "Evaluations and data", "dec usaidlearninglab usaid-ddl usaid-results usaid-roadmaps usaid-idea rtachesn evalweb qesdb knowledge libraryguides eads eadsdev explorer explorerdev ideadev map portfolio dectest cdie oig library-info"),
]
# Countries and regions with a mission website among the rebuilds (the rebuild's key, the name shown).
PLACES = [
    ("afghanistan", "Afghanistan"), ("hawkeye-info", "Africa"), ("albania projects-albania usaidbiz", "Albania"), ("armenia usaid-am", "Armenia"), ("azerbaijan", "Azerbaijan"), ("shouhardo wvb-nobojatra", "Bangladesh"), ("belarus", "Belarus"), ("bolivia usaidbolivia", "Bolivia"), ("bosnia usaid-ba", "Bosnia and Herzegovina"), ("brazil", "Brazil"), ("bulgaria", "Bulgaria"), ("cambodia", "Cambodia"), ("usaid-ge", "Caucasus"), ("centralasia", "Central Asia"), ("colombia", "Colombia"), ("croatia", "Croatia"), ("eastafrica usaidredso", "East Africa"), ("ecuador", "Ecuador"), ("egypt usaid-eg", "Egypt"), ("elsalvador", "El Salvador"), ("ethiopia usaidethiopia ethiopia-transition prime-ethiopia", "Ethiopia"), ("georgia", "Georgia"), ("ghana", "Ghana"), ("haiti", "Haiti"), ("usaid-acceso", "Honduras"), ("indonesia iuwashplus dbe-usaid", "Indonesia"), ("iraq", "Iraq"), ("jamaica", "Jamaica"), ("jordan", "Jordan"), ("kenya", "Kenya"), ("lebanon", "Lebanon"), ("liberia", "Liberia"), ("macedonia usaid-mk", "Macedonia"), ("madagascar", "Madagascar"), ("mali", "Mali"), ("mexico", "Mexico"), ("moldova", "Moldova"), ("mongolia", "Mongolia"), ("montenegro", "Montenegro"), ("speed-program", "Mozambique"), ("namibia", "Namibia"), ("nepal", "Nepal"), ("nicaragua usaid-ni", "Nicaragua"), ("nigeria", "Nigeria"), ("pacificislands", "Pacific Islands"), ("panama", "Panama"), ("paraguay", "Paraguay"), ("peru", "Peru"), ("philippines oneocean", "Philippines"), ("romania", "Romania"), ("russia", "Russia"), ("rwanda", "Rwanda"), ("senegal usaid-sn", "Senegal"), ("serbia serbia-montenegro", "Serbia and Montenegro"), ("sari-energy", "South Asia"), ("sa rcsa", "Southern Africa"), ("srilanka", "Sri Lanka"), ("tanzania", "Tanzania"), ("timor-leste usaideasttimor", "Timor-Leste"), ("uganda", "Uganda"), ("ukraine usaid-kiev", "Ukraine"), ("vietnam", "Vietnam"), ("westafricatradehub", "West Africa"), ("zambia", "Zambia"),
]

# The regions of the "Country or region" menu, as usaid.gov grouped its "Where We Work" menu. A place not named here is listed under "Other".
REGIONS = [
    ("Africa", "East Africa|Ethiopia|Ghana|Kenya|Liberia|Madagascar|Mali|Mozambique|Namibia|Nigeria|Rwanda|Senegal|Southern Africa|Tanzania|Uganda|West Africa|Zambia"),
    ("Asia", "Afghanistan|Bangladesh|Cambodia|Central Asia|Indonesia|Mongolia|Nepal|Pacific Islands|Philippines|South Asia|Sri Lanka|Timor-Leste|Vietnam"),
    ("Europe and Eurasia", "Albania|Armenia|Azerbaijan|Belarus|Bosnia and Herzegovina|Bulgaria|Caucasus|Croatia|Georgia|Macedonia|Moldova|Montenegro|Romania|Russia|Serbia and Montenegro|Ukraine"),
    ("Latin America and the Caribbean", "Bolivia|Brazil|Colombia|Ecuador|El Salvador|Haiti|Honduras|Jamaica|Mexico|Nicaragua|Paraguay|Peru"),
    ("Middle East", "Egypt|Iraq|Jordan|Lebanon"),
]

FILTER_JS = r"""<script>(function(){
var bar=document.getElementById("browse"),f=document.getElementById("filter"),n=document.getElementById("shown"),
more=document.getElementById("more"),none=document.getElementById("none"),clr=document.getElementById("clear"),
grid=document.querySelector("ul.grid"),cards=[].slice.call(grid.children),
menus=[].slice.call(bar.querySelectorAll(".mbtn")),opts=[].slice.call(bar.querySelectorAll("button[data-pick]")),picked=null,open=null;
function pan(b){return document.getElementById(b.getAttribute("aria-controls"))}
function inside(t){return open&&(open.contains(t)||pan(open).contains(t))}
function shut(back){if(!open)return;var b=open;open=null;b.setAttribute("aria-expanded","false");pan(b).hidden=true;if(back)b.focus()}
function show(){var txt=f.value.trim(),w=txt.toLowerCase().split(/\s+/),keys=picked?picked.getAttribute("data-pick").split(" "):null,c=0;
cards.forEach(function(li){var t=li.textContent.toLowerCase(),ok=(!keys||keys.indexOf(li.getAttribute("data-key"))>-1)&&w.every(function(x){return t.indexOf(x)>-1});
li.hidden=!ok;if(ok)c++});
var on=!!(picked||txt);n.textContent=(on?c+" of ":"")+cards.length+" sites";clr.hidden=!on;more.hidden=!on;none.hidden=c>0;
if(on){var term=txt||picked.getAttribute("data-label"),a=more.lastChild;a.href="search/?q="+encodeURIComponent(term);a.textContent="Search inside all sites for \u201c"+term+"\u201d"}}
function choose(b,quiet){picked=b&&b.getAttribute("data-pick")&&b!==picked?b:null;
opts.forEach(function(x){var mine=picked&&x.closest(".panel").contains(picked);x.setAttribute("aria-pressed",String(x.getAttribute("data-pick")?x===picked:!mine))});
menus.forEach(function(m){var own=!!picked&&pan(m).contains(picked);m.classList.toggle("on",own);m.querySelector(".mv").textContent=own?": "+picked.getAttribute("data-label"):""});
show();if(quiet)return;
try{var u=new URL(location.href);if(picked)u.searchParams.set("show",picked.getAttribute("data-id"));else u.searchParams.delete("show");history.replaceState(null,"",u)}catch(e){}
var y=grid.getBoundingClientRect().top+window.scrollY-bar.offsetHeight-14;if(window.scrollY>y)window.scrollTo(0,y)}
menus.forEach(function(m){m.addEventListener("click",function(){var was=open===m;shut(false);if(!was){open=m;m.setAttribute("aria-expanded","true");pan(m).hidden=false}})});
opts.forEach(function(b){b.addEventListener("click",function(){var m=open;choose(b);shut(false);if(m)m.focus()})});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&open)shut(true)});
document.addEventListener("click",function(e){if(open&&!inside(e.target))shut(false)});
document.addEventListener("focusin",function(e){if(open&&!inside(e.target))shut(false)});
f.addEventListener("input",show);
clr.addEventListener("click",function(){f.value="";choose(null);f.focus()});
bar.hidden=false;
var s=(new URLSearchParams(location.search).get("show")||"").replace(/[^a-z0-9-]/g,"");
choose(s?bar.querySelector('button[data-id="'+s+'"]'):null,true)})();</script>"""


def counts():
    """The About page's explanation of its three numbers: rebuilds listed, usaid.gov host names, and names rebuilt."""
    rows = json.load(open(os.path.join(HERE, "hosts.json"), encoding="utf-8"))
    listed = {i[0] for _, _, _, items in GROUPS for i in items}
    names = [r["rebuild"] for r in rows if r["rebuild"] in listed]
    under, own = len(set(names)), len(listed - set(names) - {"usaid"})
    return f"""<h2>What {len(listed)}, {len(names)} and {len(rows)} count</h2>
<p>This page lists <strong>{len(listed)} rebuilds</strong>. <strong>{len(rows)}</strong> counts something else: the host names under usaid.gov that the Wayback Machine saved, not every one of which was a separate website. The {len(listed)} are:</p>
<ul>
<li><strong>{under} rebuilds of sites under usaid.gov.</strong> They cover <strong>{len(names)}</strong> of the {len(rows)} names, because some take in more than one.</li>
<li><strong>{own} rebuilds of sites on their own domains</strong>, such as pmi.gov, which are not among the {len(rows)}.</li>
<li><strong>1 USAID Website Explorer</strong>, an index rather than a copy of one site.</li>
</ul>
<p>That leaves {len(rows) - len(names)} of the {len(rows)} names not rebuilt. <a href="{B}hosts/">See the list of all {len(rows)}, what each was, and which are rebuilt</a>.</p>"""


def websites():
    listed = {i[0] for _, _, _, items in GROUPS for i in items}
    cards = []
    for gid, gt, gd, items in GROUPS:
        for name, title, desc, badge in items:
            label, short, size = SHORT[name]
            b = f' <span class="badge-s">{html.escape(badge)}</span>' if badge else ""
            cards.append(
                f'<li class="it" data-key="{name}"><img src="{B}covers/small/{name}.jpg" alt="" width="84" height="53" loading="lazy">'
                f'<div><a href="{LABS}{name}/" title="{html.escape(title)}">{html.escape(label)}</a>{b}'
                f'<div class="ds">{html.escape(short)}</div><div class="sz">{html.escape(size)}</div></div></li>'
            )

    def opt(pid, label, keys):
        n = sum(1 for k in keys.split() if k in listed)
        lab = html.escape(label)
        return (f'<li><button type="button" aria-pressed="false" data-id="{pid}" data-label="{lab}" data-pick="{keys}">{lab} '
                f'<span class="c">{n}<span class="vh"> {"site" if n == 1 else "sites"}</span></span></button></li>')

    def every(label):
        return f'<button type="button" aria-pressed="true" data-pick="">{label}</button>'

    def menu(mid, label):
        return (f'<button type="button" class="mbtn" aria-expanded="false" aria-controls="p-{mid}"><span>{label}<span class="mv"></span></span>'
                '<svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M1.5 4l4.5 4.5L10.5 4" fill="none" stroke="currentColor" '
                'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>')

    topics = "".join(opt(tid, label, keys) for tid, label, keys in TOPICS)
    place = {label: keys for keys, label in PLACES}
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    regions, seen = [], set()
    for region, names in REGIONS:
        names = [n for n in names.split("|") if n in place]
        seen.update(names)
        regions.append((region, names))
    rest = [label for _, label in PLACES if label not in seen]
    if rest:
        regions.append(("Other", rest))
    places = "".join(
        f'<div class="reg"><h3>{html.escape(region)}</h3><ul class="popts">{"".join(opt(slug(n), n, place[n]) for n in names)}</ul></div>'
        for region, names in regions if names
    )

    body = f"""<div class="hero"><div class="wrap">
<div class="hl">
<p class="lede">{html.escape(DESC)} <a href="{B}about.html">About these rebuilds</a>.</p>
</div>
<div class="hs">{find_form("search/", "")}</div>
</div></div>
<div class="bbar" id="browse" hidden><div class="wrap brow">
<h2>Browse sites by</h2>
{menu("topic", "Topic")}
<div class="panel" id="p-topic" role="group" aria-label="Topic" hidden><ul class="popts"><li>{every("All topics")}</li>{topics}</ul></div>
{menu("place", "Country or region")}
<div class="panel" id="p-place" role="group" aria-label="Country or region" hidden><p class="pall">{every("All countries and regions")}</p>{places}</div>
<span class="ff"><label for="filter">or filter</label><input id="filter" type="search" autocomplete="off" placeholder="Type a name or word"></span>
<p id="shown" role="status"></p>
<button type="button" id="clear" hidden>Clear</button>
</div></div>
<div class="wrap">
<p class="fmore" id="more" hidden><span id="none">No rebuilt site matches. </span><a href="search/">Search inside all sites</a></p>
<ul class="grid" aria-label="The rebuilt sites">{"".join(cards)}</ul>
<section class="frame" aria-labelledby="frame-h">
<h2 id="frame-h">The public record, and the USAID Files</h2>
<p>As of December 25, 2026, the home page of usaid.gov is titled “USAID Files.” It offers two downloadable batches of internal USAID documents, Batch 1 (248 files, a 1.1 GB ZIP) and Batch 2 (211 files, a 67 MB ZIP), published, the page says, in the interest of transparency and accountability. Many of the listed titles concern the agency’s work on information integrity and resilience.</p>
<p>Those files are one selection of documents. The public record of USAID’s work is much larger: decades of websites, evaluations, environmental reviews, open data, project sites, blogs and stories, produced on behalf of the American people by the agency and by the partners, contractors, researchers and communities who carried out its work. That record belongs to the public, and the public can only use it if it can still be found, read, searched and cited.</p>
<p>These rebuilds put that record back within reach. Each one shows a site as the Wayback Machine saved it, with the capture dates stated on the page, so that anyone can see what USAID and its partners told the public and when. They sit alongside the USAID Files rather than in place of them.</p>
</section>
</div>
{FILTER_JS}"""
    return page(f"Websites · {TITLE}", body, DESC, "sites", "websites.html", home=True)


FRONT_CSS = """
.fr{max-width:1080px;margin:0 auto;padding:0 18px 36px;font:16px/1.45 var(--f)}
.fr h2.big{font:300 clamp(28px,4vw,40px)/1.15 var(--f);margin:30px 0 6px}
.fr .lede{color:var(--mut);margin:0 0 20px}.fr .lede a{white-space:nowrap}
.sbox{background:var(--card);border:1px solid var(--rule);border-radius:12px;padding:16px}
.sbox fieldset{border:0;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:8px}.sbox legend{font-weight:700;padding:0;margin-bottom:8px}
.sbox label{border:1px solid var(--rule);border-radius:99px;padding:6px 14px;cursor:pointer;display:flex;gap:6px;align-items:center}
.sbox label:has(input:checked){border-color:var(--btn);background:var(--tint);font-weight:600}
.srow{display:flex;gap:10px;flex-wrap:wrap}.srow input{flex:1 1 16rem;min-width:0;font:inherit;padding:11px 12px;border:1px solid var(--mut);border-radius:8px;background:var(--bg);color:var(--ink)}
.srow input::placeholder{color:var(--mut);opacity:1}
.srow button{font:700 16px var(--f);background:var(--btn);color:#fff;border:0;border-radius:8px;padding:11px 26px;cursor:pointer}
.doors{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:16px;margin:26px 0}
.door{background:var(--card);border:1px solid var(--rule);border-top:5px solid var(--c);border-radius:12px;padding:18px;display:flex;flex-direction:column}
.door h3{margin:0;font:700 22px/1.2 var(--f)}.door .num{font-size:32px;font-weight:700;margin:8px 0 0}.door .num small{font-size:15px;font-weight:600;color:var(--mut)}
.door p{margin:8px 0 12px}.door h4{font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);margin:6px 0}
.door ul{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0 0 16px;padding:0}
.door li a{display:inline-block;border:1px solid var(--rule);border-radius:99px;padding:4px 11px;font-size:15px;text-decoration:none}
.door a.go{margin-top:auto;text-align:center;background:var(--c);color:#fff;text-decoration:none;font-weight:700;border-radius:8px;padding:10px}
"""
# Addresses that used to mean the list of sites go on to it, with whatever they asked for.
MOVED = '<script>if(/[?&](show|q|scope)=/.test(location.search))location.replace("websites.html"+location.search+location.hash)</script>\n'


def front():
    u = LABS + "usaid/"

    def chips(items):
        return "".join(f'<li><a href="{h}">{html.escape(n)}</a></li>' for n, h in items)

    def door(colour, title, num, unit, text, head, items, href, go):
        return (f'<section class="door" style="--c:{colour}"><h3>{title}</h3><p class="num">{num} <small>{unit}</small></p><p>{text}</p>'
                f'<h4>{head}</h4><ul>{chips(items)}</ul><a class="go" href="{href}">{go}</a></section>')

    w = B + "websites.html?show="
    doors = (
        door("#a8431b", "Visit a website", _N, "rebuilt sites", "Browse a site with its own pages and menus, much as visitors saw it.", "Popular starting points",
             [("Health", w + "health"), ("Food and farming", w + "food"), ("Education", w + "education"), ("Kenya", w + "kenya"), ("Afghanistan", w + "afghanistan"), ("Haiti", w + "haiti")],
             B + "websites.html", "All websites")
        + door("#002f6c", "Find a document", f"{_C['library']:,}", "searchable PDFs", "Filter evaluations, reports and fact sheets by year, language, country and topic.", "By topic",
               [("Health", u + "library?topic=Health"), ("Agriculture and food", u + "library?topic=Agriculture+and+food"), ("Education", u + "library?topic=Education"),
                ("Economy and trade", u + "library?topic=Economy+and+trade"), ("Evaluations", u + "library?kind=Evaluation+or+assessment")],
               u + "library", "All documents")
        + door("#0f766e", "Look up a page or file", "4.25 million", "items", "Saved pages, videos, images and files, and whether and when they disappeared.", "Start from",
               [("Press releases", u + "press"), ("Gone after Jan 20, 2025", u + "gone-after"), ("Videos", u + "videos"), ("The site’s menu", u + "menu"), ("Timeline", u + "story")],
               u, "Explore everything")
    )
    where = {"library": u + "library", "sites": B + "search/", "pages": u + "search"}
    body = f"""<div class="fr">
<h2 class="big">USAID’s public record, from the Wayback Machine</h2>
<p class="lede">Visit its websites as they were, read its documents, or find out what happened to a particular page. <a href="{B}about.html">About these rebuilds</a>.</p>
<form class="sbox" id="s" action="{where['library']}" role="search">
<fieldset><legend>Search</legend>
<label><input type="radio" name="in" value="library" checked> Inside documents</label>
<label><input type="radio" name="in" value="sites"> Rebuilt websites</label>
<label><input type="radio" name="in" value="pages"> Titles and addresses of everything</label></fieldset>
<div class="srow"><input type="search" name="q" aria-label="Search words" placeholder="For example: malaria, land tenure, Kenya"><button>Search</button></div>
</form>
<div class="doors">{doors}</div>
</div>
<script>(function(){{var f=document.getElementById("s"),T={json.dumps(where)};
f.addEventListener("submit",function(e){{e.preventDefault();var w=f.elements.q.value.trim();location.href=T[f.elements["in"].value]+(w?"?q="+encodeURIComponent(w):"")}})}})();</script>"""
    out = page(TITLE, body, DESC, "home", "", head=f"<style>{FRONT_CSS}</style>\n{MOVED}", home=True)
    # the accessibility statement dates from a review this page has not had yet
    return re.sub(r"<!-- explorer-checks:note -->.*?<!-- /explorer-checks:note -->\n", "", out, flags=re.S)


def about():
    rows = "".join(
        f'<li><a href="{LABS}{n}/">{html.escape(t)}</a></li>'
        for _, _, _, items in GROUPS
        for n, t, _, _ in items
    )
    body = f"""<div class="prose">
<h1>About {html.escape(TITLE)}</h1>
<p>{html.escape(DESC)}</p>

{counts()}

<h2>The project</h2>
<p>This page brings together Wayback Machine Labs’ rebuilds of USAID’s websites, so that they can be found in one
place. Each rebuild is its own site, with its own About page that explains in full what it holds, what is missing,
and how it was made.</p>
<ul>{rows}</ul>

<h2>Where the material comes from</h2>
<p>Every page, file and data record in these rebuilds comes from the <a href="https://web.archive.org/">Wayback
Machine</a> at the <a href="https://archive.org/">Internet Archive</a>, which saved USAID’s websites over many years
before they went offline. Each rebuild links its pages and files to the saved copies they came from, so anyone can
check them.</p>

<h2>Dates covered</h2>
<p>Each rebuild covers a different stretch of time:</p>
<ul>
<li><b>USAID Website Explorer:</b> what the Wayback Machine saved before January 20, 2025.</li>
<li><b>USAID.gov:</b> the website as it stood on January 19, 2025, including pages removed years earlier.</li>
<li><b>USAID’s 2012–2017 and 2017–2020 websites:</b> the two frozen editions, from their newest saved copies before
they went offline in March 2025.</li>
<li><b>NeglectedDiseases.gov:</b> the newest copy of each page saved before January 31, 2025.</li>
<li><b>FeedTheFuture.gov:</b> the newest copy of each page saved before the site stopped serving its own content in January 2025.</li>
<li><b>USAID Learning Lab and the other “Links” sites (Agrilinks, BiodiversityLinks, Climatelinks, DRGLinks, EducationLinks, GenderLinks, Globalwaters.org, HealthMarketLinks, LandLinks, Marketlinks, ResilienceLinks, Urban Links):</b> the newest good copy of each page saved on or before January 19, 2025.</li>
<li><b>Environmental Compliance Database:</b> reviews from fiscal years 1974 to 2025.</li>
<li><b>Dollars to Results:</b> fiscal years 2014 to 2023.</li>
<li><b>Country Roadmaps:</b> fiscal years 2022 to 2025.</li>
<li><b>Document library (DEC), Development Data Library and IDEA:</b> see each rebuild’s About page.</li>
</ul>

<h2>When the numbers were taken</h2>
<p>The counts on this page come from each rebuild as it was built, between November 27 and December 26, 2026. Some
rebuilds were still copying files then, so their own pages may show newer counts.</p>

<h2>What is left out</h2>
<ul>
<li><b>Other USAID sites.</b> USAID ran far more sites than these {n_sites()}. The <a href="{LABS}usaid/">USAID Website
Explorer</a> lists everything the Wayback Machine saved from usaid.gov and {n_hosts() - 1} related host names, including the ones not
rebuilt here; see <a href="{B}hosts/">the list of all {n_hosts()}</a>.</li>
<li><b>What the Wayback Machine never saved.</b> Some pages, files and data were never saved, often because a site
loaded them only when a visitor clicked. Each rebuild says what it is missing.</li>
</ul>

<h2>Searching all of them</h2>
<p>The <a href="{B}search/">search page</a> sends your words to every rebuild and shows each one’s own answer: how many
matches it has, and its first five. Nothing is indexed here. What is searched differs from site to site (the text of
pages on the website rebuilds, titles in the document libraries, names in the dashboards); the search page lists it
for each.</p>
<p>Every page of every rebuild also carries a bar at the top that leads back here and lists the other rebuilds.</p>

<h2>How it was built</h2>
<p>These pages are plain HTML and CSS, written by a short Python script; the search page adds one small script that
asks each rebuild for its matches. The rebuilds themselves were made from the
Wayback Machine’s list of saved addresses for each site: we copied each saved page and file, checked that it was
complete, and built the site from those copies.</p>

<h2>Built on web archives</h2>
<p>This site was built from web archives available through the Wayback Machine. Much of the archived material from U.S. government websites was collected as part of the <a href="https://eotarchive.org/">End of Term Web Archive</a>, a collaboration that has preserved federal government websites at the end of presidential administrations. The project&rsquo;s current partners are Archive Team, the Common Crawl Foundation, the Environmental Data &amp; Governance Initiative (EDGI), infoDOCKET / Gary Price, the Internet Archive, the Library Innovation Lab at Harvard Law School, Stanford University Libraries, the University of North Texas Libraries and Webrecorder. Earlier partners were the California Digital Library, George Washington University Libraries, the Library of Congress, the U.S. Government Publishing Office and the U.S. National Archives and Records Administration. Learn more at <a href="https://eotarchive.org/">eotarchive.org</a>.</p>

<h2>Web archives</h2>
<p>Web archives are welcome to capture this site. If your crawler has trouble capturing it, contact
<a href="mailto:info@archive.org">info@archive.org</a>.</p>

<h2>Who made it</h2>
<p>This site was made by Claude, an AI model made by Anthropic, working in Claude Code at the direction of Mark Graham
(Internet Archive). Mark Graham decided what it should be and what it should cover; Claude did the research and wrote
the code.</p>

<p class="note">These are not USAID websites. To send a correction or ask for something to be removed, contact
<a href="mailto:info@archive.org">info@archive.org</a>.</p>
</div>"""
    return page(f"About · {TITLE}", body, DESC, "about", "about.html")


def hosts():
    """hosts/index.html: every host name under usaid.gov that the Website Explorer lists, and whether it is rebuilt.
    The data is tools/hosts.json. Staff and test systems carry no "today" entry."""
    global B
    keep, B = B, "../"
    rows = json.load(open(os.path.join(HERE, "hosts.json"), encoding="utf-8"))
    done = sum(1 for r in rows if r["rebuild"])
    order = ["Main website", "Archived editions", "Country missions", "Programs and partnerships", "Document library",
             "Data and maps", "Blog and stories", "Inspector General", "Early sites (info.usaid.gov)", "Other", "Staff, partner and test systems"]
    out = []
    for g in order:
        part = sorted((r for r in rows if r["group"] == g), key=lambda r: r["host"])
        body = "".join(
            '<tr data-s="%d"><th scope="row">%s</th><td>%s</td><td>%s</td><td class="num">%s</td><td>%s</td><td>%s</td></tr>' % (
                1 if r["rebuild"] else 0, html.escape(r["host"]), html.escape(r["summary"]),
                f'<a href="{LABS}{r["rebuild"]}/">Rebuilt<span class="vh">: {html.escape(r["host"])}</span></a>' if r["rebuild"] else "Not rebuilt",
                f'{r["saved"]:,}', r["first"] if r["first"] == r["last"] else f'{r["first"]}–{r["last"]}', html.escape(r["today"]) or "Not listed")
            for r in part)
        out.append(f'<section><h2>{html.escape(g)} <span class="cnt">({len(part)})</span></h2><div class="tw" role="region" aria-label="{html.escape(g)}" tabindex="0">'
                   '<table class="hosts"><thead><tr><th scope="col">Host name</th><th scope="col">What it was</th><th scope="col">Rebuild</th>'
                   '<th scope="col">Addresses saved</th><th scope="col">Years</th><th scope="col">December 24, 2026</th></tr></thead>'
                   f'<tbody>{body}</tbody></table></div></section>')
    desc = f"The {len(rows)} host names under usaid.gov that the Wayback Machine saved, what each was, and which are rebuilt."
    body = f"""<style>
.tw{{overflow-x:auto}}table.hosts{{border-collapse:collapse;width:100%;min-width:760px;font:14px/1.4 var(--f)}}
table.hosts th,table.hosts td{{border-bottom:1px solid var(--rule);padding:6px 8px;text-align:left;vertical-align:top}}
table.hosts thead th{{border-bottom:2px solid var(--rule)}}table.hosts td:nth-child(2){{width:46%}}table.hosts th[scope=row]{{font-weight:600;overflow-wrap:anywhere}}
.num{{white-space:nowrap}}.vh{{position:absolute;left:-999px}}.cnt{{color:var(--mut);font-weight:400}}
.hf{{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:14px 0;font:16px var(--f)}}
.hf input,.hf select{{font:16px var(--f);padding:7px 9px;border:1px solid var(--mut);border-radius:6px;background:var(--card);color:var(--ink)}}
</style>
<h1>{len(rows)} host names under usaid.gov</h1>
<p>The Wayback Machine saved pages from {len(rows)} host names under usaid.gov before January 20, 2025. Not every one was a separate website: many are staff, partner or test systems, some are early or duplicate servers, and a few are the same host written with a port number.</p>
<p><strong>{done} of them are rebuilt. {len(rows) - done} are not.</strong> Other rebuilds listed on <a href="{B}websites.html">the websites page</a> are of USAID sites on their own domain names, such as pmi.gov or agrilinks.org, and are not in this list.</p>
<p>Descriptions come from the names and saved pages of each host. “Addresses saved” counts everything captured at the host, including repeats of the same content and pages that only forward or show errors. The last column is what each name did when checked on December 24, 2026; it is not given for staff and test systems.</p>
<div class="hf" hidden id="hf"><label for="hq">Find a host or word</label> <input id="hq" type="search" autocomplete="off">
<label for="hs">Show</label> <select id="hs"><option value="">All</option><option value="1">Rebuilt</option><option value="0">Not rebuilt</option></select>
<span id="hn" role="status"></span></div>
{"".join(out)}
<script>(function(){{var f=document.getElementById("hf"),q=document.getElementById("hq"),s=document.getElementById("hs"),n=document.getElementById("hn"),
S=[].slice.call(document.querySelectorAll("#main section"));f.hidden=false;
function go(){{var w=q.value.trim().toLowerCase(),t=0;S.forEach(function(x){{var c=0;[].forEach.call(x.querySelectorAll("tbody tr"),function(r){{
var ok=(!w||r.textContent.toLowerCase().indexOf(w)>=0)&&(!s.value||r.dataset.s===s.value);r.hidden=!ok;if(ok)c++}});x.hidden=!c;t+=c}});
n.textContent=t+" of {len(rows)} shown"}}q.addEventListener("input",go);s.addEventListener("change",go);go()}})();</script>"""
    out = page(f"{len(rows)} host names under usaid.gov · {TITLE}", body, desc, "", "hosts/")
    B = keep
    return out


def notfound():
    global B
    B = SITE
    body = f"""<div class="prose"><h1>Page not found</h1><p>There is no page at this address.
<a href="{SITE}">See all of USAID’s rebuilt sites</a>.</p></div>"""
    return page(f"Page not found · {TITLE}", body, DESC, "", "404.html")


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "search"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "hosts"), exist_ok=True)
    for name, text in (
        ("index.html", front()),
        ("websites.html", websites()),
        ("about.html", about()),
        ("search/index.html", search()),
        ("search/search.js", search_js()),
        ("404.html", notfound()),
        ("hosts/index.html", hosts()),
    ):
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(text)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for p in ("", "websites.html", "about.html", "hosts/"))
        + "</urlset>\n"
    )
    open(os.path.join(OUT, "robots.txt"), "w").write(f"Sitemap: {SITE}sitemap.xml\n")
    print("wrote", OUT)
