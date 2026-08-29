import { neon } from '@neondatabase/serverless';
import { NextResponse } from 'next/server';

// ใส่ Connection string ของคุณที่นี่ หรือดึงจาก process.env.DATABASE_URL
const sql = neon("postgresql://neondb_owner:npg_RX3ydY4PLnph@ep-wandering-flower-ayyx7xut-pooler.c-5.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require");

// GET: ดึงคำศัพท์ทั้งหมดมาใช้ตรวจสอบ
export async function GET() {
  try {
    const rows = await sql`SELECT word, label FROM custom_words`;
    return NextResponse.json(rows);
  } catch (error) {
    return NextResponse.json({ error: String(error) }, { status: 500 });
  }
}

// POST: บันทึกหรืออัปเดตคำศัพท์ใหม่
export async function POST(req: Request) {
  try {
    const { text, label } = await req.json();
    const word = text?.trim();
    
    if (!word) {
      return NextResponse.json({ error: 'Word is required' }, { status: 400 });
    }

    await sql`
      INSERT INTO custom_words (word, label) 
      VALUES (${word}, ${label})
      ON CONFLICT (word) 
      DO UPDATE SET label = EXCLUDED.label
    `;

    return NextResponse.json({ message: 'Success', word, label });
  } catch (error) {
    return NextResponse.json({ error: String(error) }, { status: 500 });
  }
}
