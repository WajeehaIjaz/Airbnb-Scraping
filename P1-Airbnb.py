import requests
from bs4 import BeautifulSoup
import pandas as pd
name_lst=[]
price_lst=[]
reviews_lst=[]
desc_lst=[]

url="https://www.airbnb.com/s/Delhi--India/homes?adults=1&refinement_paths%5B%5D=%2Fhomes&place_id=ChIJL_P_CXMEDTkRw0ZdG-0GVvw&location=Delhi%2C+India"
r=requests.get(url)
soup=BeautifulSoup(r.text,"lxml")
try:
    while True:

        name=soup.find_all("div",class_="t1jojoys atm_g3_1kw7nm4 atm_ks_15vqwwr atm_sq_1l2sidv atm_9s_cj1kg8 atm_6w_1e54zos atm_fy_1vgr820 atm_7l_hfv0h6 atm_cs_1mexzig atm_w4_1eetg7c atm_ks_zryt35__1rgatj2 dir dir-ltr")
        for i in name:
            n=i.text
            name_lst.append(n)
        # print(name_lst)
        price=soup.find_all("span",class_="u174bpcy atm_7l_mhi6a6 atm_cs_80qqwn atm_rd_14k51in atm_rq_glywfm atm_cs_l3jtxx__1v156lz dir dir-ltr")
        for i in price:
            p=i.text
            price_lst.append(p)
        # print(price_lst)

        reviews=soup.find_all("span",class_="a8jt5op atm_3f_idpfg4 atm_7h_hxbz6r atm_7i_ysn8ba atm_e2_t94yts atm_ks_zryt35 atm_l8_idpfg4 atm_vv_1q9ccgz atm_vy_t94yts au0q88m atm_mk_stnw88 atm_tk_idpfg4 dir dir-ltr")
        for i in reviews:
            r=i.text
            reviews_lst.append(r)
        # print(reviews_lst)

        desc=soup.find_all("span",class_="t6mzqp7 atm_g3_1kw7nm4 atm_ks_15vqwwr atm_sq_1l2sidv atm_9s_cj1kg8 atm_6w_1e54zos atm_fy_kb7nvz atm_7l_xeyu1p atm_am_qk3dho atm_ks_zryt35__1rgatj2 dir dir-ltr")
        for i in desc:
            d=i.text
            desc_lst.append(d)
        # print(desc_lst)

        ## links to Next pages
        np=soup.find("a",{"aria-label":"Next"}).get("href")
        cnp="https://www.airbnb.com"+np                #hostname ,complete new page
        # print(cnp)

        url= cnp
        r=requests.get(url)
        soup=BeautifulSoup(r.text,"lxml")
except:
       pass

#for equal rows
min_len = min(len(name_lst), len(price_lst), len(desc_lst), len(reviews_lst))

name_lst = name_lst[:min_len]
price_lst = price_lst[:min_len]
desc_lst = desc_lst[:min_len]
reviews_lst = reviews_lst[:min_len]
df=pd.DataFrame({"Name":name_lst,"Price":price_lst,"Description":desc_lst,"Reviews":reviews_lst})
print(df)
df.to_csv("Airbnd-Delhi.csv")
