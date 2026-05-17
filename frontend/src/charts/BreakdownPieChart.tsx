import { Cell, Pie, PieChart, ResponsiveContainer, Tooltip } from 'recharts';

const COLORS = ['#2563eb', '#10b981', '#f97316', '#8b5cf6', '#14b8a6'];

export function BreakdownPieChart({ data }: { data: Array<{ category: string; revenue: number }> }) {
  return (
    <ResponsiveContainer width="100%" height={280}>
      <PieChart>
        <Pie data={data} dataKey="revenue" nameKey="category" innerRadius={58} outerRadius={100} paddingAngle={2}>
          {data.map((item, index) => <Cell key={item.category} fill={COLORS[index % COLORS.length]} />)}
        </Pie>
        <Tooltip />
      </PieChart>
    </ResponsiveContainer>
  );
}
