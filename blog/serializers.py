from rest_framework import serializers
from .models import Post
class PostSerializer(serializers.ModelSerializer):
    author_name=serializers.ReadOnlyField(source='author.username')
    class Meta:
        model = Post
        fields = ['id','title','content','date','author_name','pic']
    def validate_title(self,value):
        forbidden_words=['scam','fake','spam']
        print("Check in progress...")
        if any(word in value.lower() for word in forbidden_words ):
            raise serializers.ValidationError("forbidden word")
        return value
    def validate(self,data):
        title=data.get('title','')
        content=data.get('content','')
        if title.strip() == content.strip():
            raise serializers.ValidationError({"content": "لا يمكن أن يكون محتوى المقال مطابقاً تماماً للعنوان!"})
        return data
    