import pandas as pd
import xml.etree.ElementTree as ET

# <car_model>corolla altis</car_model>
# <year_of_manufacture>2016</year_of_manufacture>
# <price>21985.074626865673</price>
# <fuel>Diesel</fuel>
def extract_from_xml(file):
    df = pd.DataFrame(columns=['car_model','year_of_manufacture','price','fuel'])
    tree = ET.parse(file)
    root = tree.getroot()
    for row in root:
        car_model = row.find('car_model').text
        year_of_manufacture = row.find('year_of_manufacture').text
        price = row.find('price').text
        fuel = row.find('fuel').text
        df = pd.concat([df, pd.DataFrame([{'car_model':car_model,'year_of_manufacture':year_of_manufacture,'price':price,'fuel':fuel}])], ignore_index=True)
    return df
