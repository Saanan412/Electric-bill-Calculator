# Electric Bill Calculator — Streamlit Web App

This version converts the original console-based Electric Bill Calculator into a Streamlit web application.

## Important

The billing calculation logic has not been changed.

The original `electicitybill.py` calculation remains intact:
- Up to 100 units: Rs. 10/unit
- 101–200 units: Rs. 15/unit for units above 100
- 201–300 units: Rs. 20/unit for units above 200
- Above 300 units: Rs. 25/unit for units above 300
- Fixed charge: Rs. 150
- Late-payment fee: Rs. 500

## Files

- `app.py` — Streamlit web interface
- `electicitybill.py` — original billing and JSON storage logic
- `requirements.txt` — dependency
- `README.md` — project documentation
- `bills.json` — created automatically when the first bill is saved

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push these files to your GitHub repository.
2. Open Streamlit Community Cloud.
3. Sign in with GitHub.
4. Select your repository.
5. Select the `main` branch.
6. Set the main file to `app.py`.
7. Click Deploy.

Your application will receive a public `streamlit.app` URL.
