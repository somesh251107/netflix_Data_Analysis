# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 07:26:45 2025

@author: Shree
"""
#import libay
import pandas as pd
import matplotlib.pyplot as plt

#load data
df = pd.read_csv("netflix_titles.csv")

#clean data
df = df.dropna(subset=['type','release_year','rating','country','duration'])

type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values, color=['skyblue','orange'])
plt.title('Number of movies VS TVshow on Netflix')
plt.xlabel('type')
plt.ylabel('count')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png')
plt.show()


rating_counts = df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%')
plt.title('persentage of content_Rating ')
plt.tight_layout()
plt.savefig("contant_Ratin.png")
plt.show()

'''
movie_df = df[df['type']=='movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace(' min','').astype(int)

plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'],bins=30, color='purple', edgecolor='black')
plt.title('Distribution of Movie Duration')
plt.xlabel('Duration(minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('movie_duration_histogram.png')
plt.show()'''


movie_df = df[df['type'] == 'Movie'].copy()  # Fix: added ()

movie_df['duration_int'] = movie_df['duration'].str.replace('min', '').astype(int)


plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'], bins=30, color='purple', edgecolor='black')  # Fix: 'greay' → 'grey'
plt.title('Distribution of Movie Duration')
plt.xlabel('Duration (minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('movie_duration_histogram.png')
plt.show()

country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index, country_counts.values, color='red')
plt.title('top 10 countries by number of shows')
plt.xlabel('Dnumber of shows')
plt.ylabel('country')
plt.tight_layout()
plt.savefig('Top10_countries.png')
plt.show()


release_counts = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_counts.index, release_counts.values, color='red')
plt.title('Release year VS Number of shows')
plt.xlabel('Release year')
plt.ylabel('Number of shows')
plt.tight_layout()
plt.savefig('release_year_Scatter.png')
plt.show()

content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)

fig, ax= plt.subplots(1,2, figsize=(12,5))

#first subplot:movies
ax[0].plot(content_by_year.index, content_by_year['Movie'], color='blue')
ax[0].set_title("Movies released year")
ax[0].set_xlabel('year')
ax[0].set_ylabel('number of movies')

#secound subplot: TV shows
ax[0].plot(content_by_year.index, content_by_year['TV Show'], color='red')
ax[0].set_title("tv shows released year")
ax[0].set_xlabel('year')
ax[0].set_ylabel('number of movies')

fig.suptitle('Compareasion of movies and TV shows reeased over year')

plt.tight_layout()
plt.savefig('movies_tv_shows_compareasion.png')
plt.show()