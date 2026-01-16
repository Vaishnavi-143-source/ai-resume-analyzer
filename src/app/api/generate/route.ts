import { NextRequest, NextResponse } from 'next/server';
import OpenAI from 'openai';
import { openai } from '../../../lib/openai';

export async function POST(request: NextRequest) {
  try {
    const formData = await request.formData();
    const image = formData.get('image') as File;

    if (!image) {
      return NextResponse.json({ error: 'No image provided' }, { status: 400 });
    }

    // Convert image to base64
    const bytes = await image.arrayBuffer();
    const buffer = Buffer.from(bytes);
    const base64Image = buffer.toString('base64');
    const mimeType = image.type;

    const response = await openai.chat.completions.create({
      model: 'gpt-4o-mini',
      messages: [
        {
          role: 'user',
          content: [
            {
              type: 'text',
              text: 'Generate a creative and engaging caption for this image. Make it suitable for social media.',
            },
            {
              type: 'image_url',
              image_url: {
                url: `data:${mimeType};base64,${base64Image}`,
              },
            },
          ],
        },
      ],
      max_tokens: 100,
    });

    const caption = response.choices[0]?.message?.content?.trim();

    if (!caption) {
      return NextResponse.json({ error: 'Failed to generate caption' }, { status: 500 });
    }

    return NextResponse.json({ caption });
  } catch (error) {
    console.error('Error generating caption:', error);
    return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
  }
}
