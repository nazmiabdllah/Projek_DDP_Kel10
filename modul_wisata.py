from urllib.parse import urlparse
import streamlit as st
import time


  
def stream_per_huruf(kalimat, kecepatan=0.04):
              for karakter in kalimat:
                  yield karakter
                  time.sleep(kecepatan)

  