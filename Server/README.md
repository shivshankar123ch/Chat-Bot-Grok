create virtualenvirnment: python -m venv venv
Activate venv: venv\Scripts\ativate
pip install -r requirements.txt

#code run
uvicorn main:app --reload

#GET
#postman
http://127.0.0.1:8000/test 

#Swagger
http://127.0.0.1:8000/docs#/default/test_test_get


#API KEY
#console.x.ai
#huggingFACE
#Openai
https://console.groq.com/keys
https://console.x.ai/team/df691be2-53ed-4f25-8c55-471034ab3dff/api-keys
https://huggingface.co/settings/tokens
https://app.pinecone.io/organizations/-OcXBWsQrBbnOnQGCqiC/projects/03ef6f3e-8ed8-4b30-b2e4-9073904db2e9/indexes



#Run UI
(venv) C:\Users\shivs\OneDrive\Desktop\Chatbot\Client>streamlit run app.py
# Run API
uvicorn main:app --reload
streamlit run app.py
