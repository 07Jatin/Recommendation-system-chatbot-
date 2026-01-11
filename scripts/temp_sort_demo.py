from chatbot_streamlit import get_sample_data

ds = get_sample_data()
for i in ds.movies:
    print('before', i.name, i.rating)
# set rating None for two items
if len(ds.movies) >= 3:
    ds.movies[1].rating = None
    ds.movies[2].rating = None
items = ds.movies
# safe sort
top_items = sorted(items, key=lambda x: (x.rating if (x.rating is not None) else -1), reverse=True)[:3]
print('top items after setting None for some ratings:')
for t in top_items:
    print(t.name, t.rating)
